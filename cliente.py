import xmlrpc.client

# 1. Conectando aos 3 servidores (simulando a rede com portas diferentes)
hidroponico = xmlrpc.client.ServerProxy("http://localhost:8000/")
iluminacao = xmlrpc.client.ServerProxy("http://localhost:8001/")
climatizador = xmlrpc.client.ServerProxy("http://localhost:8002/")

print("=== TABLET DE CONTROLE DA ESTUFA ===\n")

# 2. Enviando um comando específico para cada atuador
print("[Ajustando configurações do dia...]")
print("->", hidroponico.ativar_irrigacao(5))
print("->", iluminacao.mudar_espectro("Azul/Vermelho"))
print("->", climatizador.definir_temperatura(22.5))

print("\n--------------------------------------------------")

# 3. O DIFERENCIAL: Relatório Geral centralizado
print("=== GERANDO RELATÓRIO GERAL DOS ATUADORES ===\n")

# O cliente puxa o dicionário de dados de cada servidor remotamente
relatorio_hidro = hidroponico.gerar_relatorio()
relatorio_luz = iluminacao.gerar_relatorio()
relatorio_clima = climatizador.gerar_relatorio()

# Imprimindo os dados formatados para o agrônomo
print(f"[{relatorio_hidro['data_hora']}] {relatorio_hidro['setor']} | {relatorio_hidro['status']}")
print(f"[{relatorio_luz['data_hora']}] {relatorio_luz['setor']}   | {relatorio_luz['status']}")
print(f"[{relatorio_clima['data_hora']}] {relatorio_clima['setor']}  | {relatorio_clima['status']}")

print("\n==================================================")