# =========================================================
# PROJETO ETL + KPIs PARA DELIVERY
# =========================================================
# Objetivo:
# - Extrair dados
# - Transformar dados
# - Calcular KPIs
# - Gerar dashboard
# - Gerar relatório
# =========================================================

# =========================
# IMPORTAÇÕES
# =========================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =========================================================
# ETAPA 1 — EXTRACT (EXTRAÇÃO)
# =========================================================

print("EXTRAINDO DADOS...")

df = pd.read_csv("pedidos.csv")

print("Dados carregados com sucesso!\n")

# =========================================================
# ETAPA 2 — TRANSFORM (TRANSFORMAÇÃO)
# =========================================================

print("TRANSFORMANDO DADOS...")

# Converter data
df["data"] = pd.to_datetime(df["data"])

# Converter hora
df["hora"] = pd.to_datetime(df["hora"], format="%H:%M", errors="coerce")

# Extrair hora numérica
df["hora_num"] = df["hora"].dt.hour

# Padronizar status
df["status"] = df["status"].str.lower()

# Converter colunas numéricas

df["tempo_entrega"] = pd.to_numeric(
    df["tempo_entrega"],
    errors="coerce"
)

df["minutos_desperdicio"] = pd.to_numeric(
    df["minutos_desperdicio"],
    errors="coerce"
)

# Remover valores nulos
df = df.dropna()

# Remover pedidos inválidos
df = df[df["valor"] > 0]

print("Transformação concluída!\n")

# =========================================================
# ETAPA 3 — LOAD (SALVAR DADOS TRATADOS)
# =========================================================

print("SALVANDO DADOS TRATADOS...")

df.to_csv("dados_tratados.csv", index=False)

print("Dados tratados salvos!\n")

# =========================================================
# ETAPA 4 — KPIs
# =========================================================

print("CALCULANDO KPIs...\n")

# =========================
# KPI 1 — TOTAL PEDIDOS
# =========================

total_pedidos = len(df)

# =========================
# KPI 2 — TOTAL VENDAS
# =========================

total_vendas = df["valor"].sum()

# =========================
# KPI 3 — TICKET MÉDIO
# =========================

ticket_medio = df["valor"].mean()

# =========================
# KPI 4 — TEMPO MÉDIO ENTREGA
# =========================

entregues = df[df["status"] == "entregue"]

tempo_medio = entregues["tempo_entrega"].mean()

# =========================
# KPI 5 — TAXA CANCELAMENTO
# =========================

cancelados = len(df[df["status"] == "cancelado"])

taxa_cancelamento = (cancelados / total_pedidos) * 100

# =========================
# KPI 6 — HORÁRIO DE PICO
# =========================

horario_pico = df["hora_num"].value_counts().idxmax()

# =========================
# KPI 7 — DESPERDÍCIO TOTAL
# =========================

desperdicio_total = df["minutos_desperdicio"].sum()

# =========================
# KPI 8 — MÉDIA DESPERDÍCIO
# =========================

media_desperdicio = df["minutos_desperdicio"].mean()

# =========================================================
# EXIBIR KPIs
# =========================================================

print("========== KPIs DELIVERY ==========\n")

print(f"Total de Pedidos: {total_pedidos}")

print(f"Total de Vendas: R$ {total_vendas:.2f}")

print(f"Ticket Médio: R$ {ticket_medio:.2f}")

print(f"Tempo Médio de Entrega: {tempo_medio:.2f} min")

print(f"Taxa de Cancelamento: {taxa_cancelamento:.2f}%")

print(f"Horário de Pico: {horario_pico}h")

print(f"Desperdício Total: {desperdicio_total}")

print(f"Média de Desperdício: {media_desperdicio:.2f}")

# =========================================================
# ETAPA 5 — DASHBOARD
# =========================================================

print("\nGERANDO DASHBOARD...")

sns.set(style="whitegrid")

fig, ax = plt.subplots(2, 2, figsize=(14, 10))

# =========================
# GRÁFICO 1 — VENDAS
# =========================

ax[0,0].bar(
    ["Vendas"],
    [total_vendas],
    color="green"
)

ax[0,0].set_title("Total de Vendas")

# =========================
# GRÁFICO 2 — PEDIDOS POR HORA
# =========================

pedidos_hora = df["hora_num"].value_counts().sort_index()

sns.barplot(
    x=pedidos_hora.index,
    y=pedidos_hora.values,
    hue=pedidos_hora.index,
    palette="Blues_d",
    legend=False,
    ax=ax[0,1]
)

ax[0,1].set_title("Pedidos por Hora")
ax[0,1].set_xlabel("Hora")
ax[0,1].set_ylabel("Pedidos")

# =========================
# GRÁFICO 3 — STATUS PEDIDOS
# =========================

status_counts = df["status"].value_counts()

ax[1,0].pie(
    status_counts.values,
    labels=status_counts.index,
    autopct='%1.1f%%'
)

ax[1,0].set_title("Status dos Pedidos")

# =========================
# GRÁFICO 4 — TEMPO ENTREGA
# =========================

sns.histplot(
    entregues["tempo_entrega"],
    bins=10,
    kde=True,
    ax=ax[1,1],
    color="orange"
)

ax[1,1].set_title("Distribuição Tempo de Entrega")
ax[1,1].set_xlabel("Minutos")

plt.tight_layout()

plt.show()

# =========================================================
# ETAPA 6 — RELATÓRIO AUTOMÁTICO
# =========================================================

print("GERANDO RELATÓRIO...\n")

with open("relatorio_delivery.txt", "w", encoding="utf-8") as relatorio:

    relatorio.write("=====================================\n")
    relatorio.write("RELATÓRIO ANALÍTICO DELIVERY\n")
    relatorio.write("=====================================\n\n")

    relatorio.write(f"Total de Pedidos: {total_pedidos}\n")

    relatorio.write(f"Total de Vendas: R$ {total_vendas:.2f}\n")

    relatorio.write(f"Ticket Médio: R$ {ticket_medio:.2f}\n")

    relatorio.write(f"Tempo Médio de Entrega: {tempo_medio:.2f} min\n")

    relatorio.write(f"Taxa de Cancelamento: {taxa_cancelamento:.2f}%\n")

    relatorio.write(f"Horário de Pico: {horario_pico}h\n")

    relatorio.write(f"Desperdício Total: {desperdicio_total}\n")

    relatorio.write(f"Média de Desperdício: {media_desperdicio:.2f}\n")

print("RELATÓRIO GERADO COM SUCESSO!")

# =========================================================
# FIM DO PROJETO
# =========================================================