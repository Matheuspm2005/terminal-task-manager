import sys

if len(sys.argv < 2):
    print("Erro. Digite e especifique o comando a ser realizado.")
    print("Uso: python3 app.py [add|list|remove] [tarefa].")
    sys.exit(1)
operacao = sys.argv[1].lower
if operacao == "add":
    if len(sys.argv < 3):
        print("Insira a tarefa a ser adicionada.")
        print("Exemplo: add 'Estudar'")
        sys.exit(1)
    tarefa = sys.argv[2]
    #adicionar funcoes para salvar em um arquivo
elif operacao == "remove":
    if len(sys.argv < 3):
        print("Insira a tarefa a ser removida.")
        print("Exempo: remove 'Jogar_futebol'")
        sys.exit(1)
    tarefa = sys.argv[2]
    #adicionar funcoes para remover tarefas salvas
elif operacao == "list":
    print("listando tarefas salvas:")
    #listar as tarefas salvas no arquivo
else:
    print(f"operacao '{operacao}' desconhecida. Comandos validos: add, remove, list")

