import sys

if len(sys.argv) < 2:
    print("Erro. Digite e especifique o comando a ser realizado.")
    print("Uso: python3 app.py [add|list|remove] [tarefa].")
    sys.exit(1)

operacao = sys.argv[1].lower()

if operacao == "add":
    if len(sys.argv) < 3:
        print("Insira a tarefa a ser adicionada.")
        print("Exemplo: add 'Estudar'")
        sys.exit(1)
        #adicionar funcao para adicionar tarefa ao arquivo

elif operacao == "remove":
    if len(sys.argv) < 3:
        print("Especifique o ID da tarefa a ser removida")
        print("Exempo: remove 2")
        sys.exit(1)
        #adicionar funcao para remover tarefa do arquivo

elif operacao == "list":
    print("listando tarefas salvas:")
    #adiconar funcao para listar as tarefas do arquivo
    
else:
    print(f"operacao '{operacao}' desconhecida. Comandos validos: add, remove, list")