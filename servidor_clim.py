from xmlrpc.server import SimpleXMLRPCServer
import datetime

# Memória (estado) do Climatizador
temperatura_atual = 25.0
exaustores_abertos = False

def definir_temperatura(graus):
    global temperatura_atual
    temperatura_atual = graus
    print(f"[SISTEMA] Temperatura ajustada para {graus}°C.")
    return f"Status: Temperatura definida para {graus}°C."

def abrir_exaustores():
    global exaustores_abertos
    exaustores_abertos = True
    print("[SISTEMA] Exaustores abertos.")
    return "Status: Exaustores estão ABERTOS."

def gerar_relatorio():
    print("[SISTEMA] Gerando relatório diário...")
    estado_exaustor = "Abertos" if exaustores_abertos else "Fechados"
    
    relatorio = {
        "setor": "Climatizador",
        "status": f"Operacional. Temperatura: {temperatura_atual}°C | Exaustores: {estado_exaustor}",
        "data_hora": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return relatorio

# Porta 8002 para simular o terceiro computador
servidor = SimpleXMLRPCServer(("localhost", 8002))
print("Servidor do Climatizador aguardando conexões na porta 8002...")

servidor.register_function(definir_temperatura, "definir_temperatura")
servidor.register_function(abrir_exaustores, "abrir_exaustores")
servidor.register_function(gerar_relatorio, "gerar_relatorio")

servidor.serve_forever()