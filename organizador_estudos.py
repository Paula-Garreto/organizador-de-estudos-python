"""
Organizador de Estudos
Projeto Integrador - Laboratório de Programação
Linguagem: Python 3

Permite cadastrar, listar, concluir e excluir tarefas de estudo.
As tarefas ficam salvas no arquivo tarefas.json.
"""

import json
from pathlib import Path

ARQUIVO_DADOS = Path(__file__).with_name("tarefas.json")


def carregar_tarefas():
    if ARQUIVO_DADOS.exists():
        try:
            with ARQUIVO_DADOS.open("r", encoding="utf-8") as arquivo:
                return json.load(arquivo)
        except (json.JSONDecodeError, OSError):
            print("Aviso: não foi possível ler os dados. Uma lista vazia será iniciada.")
    return []


def salvar_tarefas(tarefas):
    with ARQUIVO_DADOS.open("w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, ensure_ascii=False, indent=4)


def adicionar_tarefa(tarefas):
    descricao = input("Digite a atividade de estudo: ").strip()
    if not descricao:
        print("A atividade não pode ficar vazia.")
        return
    tarefas.append({"descricao": descricao, "concluida": False})
    salvar_tarefas(tarefas)
    print("Atividade cadastrada com sucesso!")


def listar_tarefas(tarefas):
    print("\n--- MINHAS ATIVIDADES ---")
    if not tarefas:
        print("Nenhuma atividade cadastrada.")
        return
    for numero, tarefa in enumerate(tarefas, start=1):
        status = "Concluída" if tarefa["concluida"] else "Pendente"
        print(f"{numero}. {tarefa['descricao']} - {status}")


def concluir_tarefa(tarefas):
    listar_tarefas(tarefas)
    if not tarefas:
        return
    try:
        numero = int(input("Digite o número da atividade concluída: "))
        if 1 <= numero <= len(tarefas):
            tarefas[numero - 1]["concluida"] = True
            salvar_tarefas(tarefas)
            print("Atividade marcada como concluída!")
        else:
            print("Número inválido.")
    except ValueError:
        print("Digite apenas um número inteiro.")


def excluir_tarefa(tarefas):
    listar_tarefas(tarefas)
    if not tarefas:
        return
    try:
        numero = int(input("Digite o número da atividade que deseja excluir: "))
        if 1 <= numero <= len(tarefas):
            removida = tarefas.pop(numero - 1)
            salvar_tarefas(tarefas)
            print(f"Atividade '{removida['descricao']}' excluída.")
        else:
            print("Número inválido.")
    except ValueError:
        print("Digite apenas um número inteiro.")


def exibir_menu():
    print("\n===== ORGANIZADOR DE ESTUDOS =====")
    print("1 - Adicionar atividade")
    print("2 - Listar atividades")
    print("3 - Marcar atividade como concluída")
    print("4 - Excluir atividade")
    print("0 - Sair")


def executar():
    tarefas = carregar_tarefas()
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            adicionar_tarefa(tarefas)
        elif opcao == "2":
            listar_tarefas(tarefas)
        elif opcao == "3":
            concluir_tarefa(tarefas)
        elif opcao == "4":
            excluir_tarefa(tarefas)
        elif opcao == "0":
            print("Até mais! Bons estudos.")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    executar()
