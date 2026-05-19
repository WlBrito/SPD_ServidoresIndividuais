from xmlrpc.server import SimpleXMLRPCServer
import datetime

# Memória (estado) do Painel UV
intensidade_atual = 0
espectro_atual = "Branco"

def ajustar_intensidade(valor):
    global intensidade_atual
    intensidade_atual = valor
    print(f"[SISTEMA] Intensidade UV ajustada para {valor}%.")
    return f"Status: Intensidade alterada para {valor}%."

def mudar_espectro(cor):
    global espectro_atual
    espectro_atual = cor
    print(f"[SISTEMA] Espectro de luz alterado para a cor {cor}.")
    return f"Status: Espectro agora é {cor}."

def gerar_relatorio():
    print("[SISTEMA] Gerando relatório diário...")
    relatorio = {
        "setor": "Painel UV",
        "status": f"Operacional. Intensidade: {intensidade_atual}% | Cor: {espectro_atual}",
        "data_hora": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return relatorio

# ATENÇÃO AQUI: Porta 8001 para simular um computador diferente
servidor = SimpleXMLRPCServer(("localhost", 8001))
print("Servidor de Iluminação UV aguardando conexões na porta 8001...")

servidor.register_function(ajustar_intensidade, "ajustar_intensidade")
servidor.register_function(mudar_espectro, "mudar_espectro")
servidor.register_function(gerar_relatorio, "gerar_relatorio")

servidor.serve_forever()