# 🌿 Sistema de Controle de Estufa Inteligente (RPC)

Este projeto foi desenvolvido como atividade prática para a disciplina de **SPD (Sistemas Paralelos e Distribuídos)**. 

O objetivo do trabalho é simular uma arquitetura de sistema distribuído para gerenciar remotamente os recursos de uma estufa automatizada (fazendas verticais e agricultura urbana) utilizando o conceito raiz de **RPC (Remote Procedure Call) puro**, implementado através da biblioteca nativa `xmlrpc` do Python.

## 🏗️ Arquitetura do Sistema

O sistema é composto por 4 nós na rede, simulados localmente através da utilização de portas diferentes (8000, 8001 e 8002). Cada nó atua de forma independente:

### Servidores (Atuadores Remotos)
Cada servidor mantém o próprio estado (memória) e escuta a rede aguardando comandos para o seu setor específico:

1. **Setor Hidropônico (`servidor_hidroponico.py` | Porta 8000):** - `ativar_irrigacao(tempo)`: Aciona as bombas e consome a água do tanque.
   - `checar_nivel_agua()`: Retorna o status atual do reservatório.

2. **Painel de Iluminação UV (`servidor_iluminacao.py` | Porta 8001):**
   - `ajustar_intensidade(valor)`: Modifica a potência das luzes.
   - `mudar_espectro(cor)`: Altera a cor do espectro luminoso.

3. **Climatizador (`servidor_climatizador.py` | Porta 8002):**
   - `definir_temperatura(graus)`: Ajusta o termostato da estufa.
   - `abrir_exaustores()`: Abre a ventilação do ambiente.

### Cliente (Terminal Controlador)
- **`cliente.py`:** Atua como o tablet/terminal do agrônomo. Ele conhece o endereço de todos os servidores, conecta-se a eles via RPC e envia os comandos de ajuste diário.

## ✨ Diferencial: Consolidação de Relatórios
Atendendo aos requisitos da proposta, foi implementada uma estrutura de **Relatório Geral**. O cliente não precisa consultar cada variável individualmente de forma manual. Com uma única rotina, o cliente solicita que cada atuador gere o seu relatório de status, trafega esses objetos via rede (como dicionários) e imprime um painel consolidado com a data, hora e situação de todos os sistemas da estufa.

## 🚀 Como Executar

**Pré-requisitos:** Python 3 instalado. (A biblioteca `xmlrpc` é built-in, não é necessário usar `pip install`).

1. Clone o repositório para sua máquina local.
2. Abra o terminal na pasta do projeto.
3. Você precisará iniciar os 3 servidores para que eles fiquem aguardando conexões. Abra terminais separados para cada um e execute:
   ```bash
   python servidor_hidroponico.py
   python servidor_iluminacao.py
   python servidor_climatizador.py
4. Com os três servidores rodando ativamente no fundo, abra um novo terminal e execute o cliente para ver o sistema distribuído em ação:
   python cliente.py
Projeto acadêmico focado no estudo prático de chamadas remotas, gestão de estado e comunicação de dados em sistemas distribuídos.
