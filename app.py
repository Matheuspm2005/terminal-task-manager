import sys
import json as js
import os

ARQUIVO = "tarefas.json"

def carregarArquivo():
    if not os.path.exists(ARQUIVO):
        return []
    else:
        with open(ARQUIVO, "r", encoding="UTF-8") as arquivo:
            return js.load(arquivo)

def salvarTarefas(lista):
    with open(ARQUIVO, "w", encoding="UTF-8") as arquivo:
        js.dump(lista, arquivo, indent=4, ensure_ascii=False)

def adicionarTarefa(lista, tarefa):
    nova_tarefa = {"id": len(lista)+1,
                   "Nome": tarefa,
                   "status": "A fazer"
                   }
    lista.append(nova_tarefa)

def removerTarefa(lista, tarefa):
    nova_lista = [item for item in lista if item['id'] != tarefa]
    for indice, item in enumerate(nova_lista):
        item['id'] = indice + 1
    return nova_lista

def listarTarefas(lista):
    if len(lista) == 0:
        print("Nenhuma tarefa registrada.")
    else:
        for item in lista:
            print(f"id: {item['id']} Nome: {item['Nome']} status: {item['status']}")

if len(sys.argv) < 2:
    print("Erro. Digite e especifique o comando a ser realizado.")
    print("Uso: python3 app.py [add|list|remove] [tarefa].")
    sys.exit(1)

operacao = sys.argv[1].lower()
lista = carregarArquivo()

if operacao == "add":
    if len(sys.argv) < 3:
        print("Insira a tarefa a ser adicionada.")
        print("Exemplo: add 'Estudar'")
        sys.exit(1)

    tarefa = sys.argv[2]
    adicionarTarefa(lista, tarefa)
    salvarTarefas(lista)
    print(f"Tarefa '{tarefa}' adicionada com sucesso!")

elif operacao == "remove":
    if len(sys.argv) < 3:
        print("Especifique o ID da tarefa a ser removida")
        print("Exempo: remove 2")
        sys.exit(1)
        
    tarefa = int(sys.argv[2])
    lista = removerTarefa(lista, tarefa)
    salvarTarefas(lista)
    print(f"Tarefa de id '{tarefa} removida com sucesso!'")

elif operacao == "list":
    print("listando tarefas salvas:")
    listarTarefas(lista)

else:
    print(f"operacao '{operacao}' desconhecida. Comandos validos: add, remove, list")
    