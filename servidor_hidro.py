from xmlrpc.server import SimpleXMLRPCServer
import datetime # Importando para pegar a hora atual

nivel_agua = 100

def ativar_irrigacao(tempo):
    global nivel_agua
    nivel_agua = nivel_agua - (tempo * 2)
    print(f"[SISTEMA] Irrigação ativada por {tempo} min. Nível: {nivel_agua}%.")
    return f"Status: Irrigação concluída."

def checar_nivel_agua():
    print("[SISTEMA] Alguém checou o nível da água.")
    return f"Nível de água atual no tanque: {nivel_agua}%"

# NOVA FUNÇÃO: O Diferencial do Relatório
def gerar_relatorio():
    print("[SISTEMA] Gerando relatório diário...")
    
    # Criamos um Dicionário simulando o "Objeto Relatório"
    relatorio = {
        "setor": "Hidropônico",
        "status": f"Operacional. Nível do tanque: {nivel_agua}%",
        "data_hora": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return relatorio

# Configuração do servidor
servidor = SimpleXMLRPCServer(("localhost", 8000))
print("Servidor do Setor Hidropônico aguardando conexões na porta 8000...")

# Registrando TODAS as funções
servidor.register_function(ativar_irrigacao, "ativar_irrigacao")
servidor.register_function(checar_nivel_agua, "checar_nivel_agua")
servidor.register_function(gerar_relatorio, "gerar_relatorio") # Registrando a nova

servidor.serve_forever()