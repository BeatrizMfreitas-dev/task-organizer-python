import datetime
import json
def carregar_dados():
    """
    Permite a leitura dos dados salvos no arquivo json, auxiliando na criação de listas caso exista um erro
    tanto por conta de dados vazios como de dados corrompidos.
    :return: retorna os dados presentes no programa criado
    """
    try:
        with open("organizador_tarefas.json", "r", encoding="utf-8") as arquivo:
            organizador_tarefas = json.load(arquivo)
            return organizador_tarefas
    except FileNotFoundError:
        organizador_tarefas = []
        print("Registro do arquivo não localizado. Iniciando um novo registro.")
        return organizador_tarefas
    except json.JSONDecodeError:
        organizador_tarefas = []
        print("Arquivo existente, mas pode estar vazio ou corrompido. Iniciando um novo registro.")
        return organizador_tarefas

def ler_dados(tarefa):
    """
    Permite que seja escrito no arquivo json os dados inseridos pelo usuário.
    :param tarefa: usa como parâmetro as tarefas cadastradas
    """
    with open("organizador_tarefas.json", "w", encoding="utf-8") as arquivo:
        json.dump(tarefa, arquivo,indent=4)

def menu():
    """
    Mostra aos usuário quais opções ele pode escolher dentro do programa em questão.
    :return: Retorna para o usuário a escolha de uma das opções disponíveis para dar continuidade nas ações permitidas
    pelo programa.
    """
    print("*" * 5, "Organização de tarefas", "*" * 5)
    print("1. Para saber sobre o programa (ABOUT)")
    print("2. Para sair do programa (QUIT)")
    print("3. Para adicionar tarefas (ADD)")
    print("4. Para listar tarefas (LIST)")
    print("5. Para atualizar tarefas (UPDATE)")
    print("6. Para remover tarefas (DELETE)")
    print("7. Para consultar status e histórico de suas tarefas (CHECK TASK)")
    try:
        op = int(input("\nDigite o número da opção desejada: "))
        return op
    except ValueError:
        print("Ops, apenas números são aceitos.\n")

def sobre():
    """
    Permite ao usuário saber sobre o programa que será executado,bem como quem criou o programa.
    """
    print("\nBem-vindo ao programa de organização criado por Beatriz!\n")
    print("\nO seguinte programa permite que você digite suas tarefas para consultar mais tarde, bem como saiba as "
                "tarefas que já realizou contendo os dados de atualização incluídos.\n")

def sair():
    """
    Mostra aos usuário quais opções ele pode escolher dentro do programa em questão.
    :return: Retorna para o usuário a escolha de uma das opções disponíveis para dar continuidade nas ações permitidas
    pelo programa.
    """
    fim = input("Você está prestes a sair do programa de organização,"
                " digite SIM para confirmar a ação ou NÃO para retornar ao menu inicial: ").upper()
    if fim == "SIM":
        print("Até breve!")
        return True
    if fim == "NÃO":
        print("Você retornará ao menu inicial!\n")
        return False
    else:
        print("Ops, parece que você não digitou um valor válido. Você retornará ao menu principal.\n")

def adicionar(numero_adicionado):
    """
    Análisa a quantidade de tarefas informadas pelo usuário.
    :param numero_adicionado: relacionado a quantidade de tarefas que o usuário cadastrará.
    :return: Retona false se a quantidade de tarefas que o usurário cadastrou for zero e true caso ele adicione uma
    quantidade maior que zero de tarefas.
    """
    if (numero_adicionado) == 0:
        print("Parece que você não tem nenhuma tarefa a realizar hoje. Mas se você se enganou, "
              "digite uma quantidade válida")
        return False
    elif (numero_adicionado) < 0:
        print("Digite um valor positivo!\n")
        return False
    return True

def lista(tarefa):
    """
    Confirma se a pessoa cadastrou tarefas válidas para serem listadas.
    :param tarefa: mostra o nome das tarefas cadastradas.
    """
    if len(tarefa) >= 1:
        print(f"Aqui estão as tarefas para hoje: ")
        for i, tarefas in enumerate(tarefa):
            print(f"Tarefa {i + 1}: {tarefas['nome']}\n")
    if not tarefa:
        print("Nenhuma tarefa cadastrada.\n")
    return

def pesquisar_tarefa(nome_tarefa, lista_de_tarefas):
    """
    Pesquisa a tarefa dentro das tarefas cadastradas, confirmando se existe um número válido de tarefas.
    :param nome_tarefa: nome da tarefa a ser buscada
    :param lista_de_tarefas: lista das tarefas cadastradas
    :return: os elementos na lista de tarefas.
    """
    for tarefas in lista_de_tarefas:
        if tarefas["nome"] == nome_tarefa:
            return tarefas

    print("Tarefa não localizada. Tente novamente.\n")
    return None

def confirmar_tarefa_cadastrada(tarefa):
    """
    Analisa se existem tarefas cadastradas na lista e retorna se a lista está vazia ou se tem dados cadastrados
    :param tarefa: lista de tarefas cadastradas
    :return: retorna false se o usuário não tiver cadastrado tarefas e retorna true caso tenham tarefaz cadastradas.
    """
    if len(tarefa) == 0:
        print("Você ainda não cadastrou tarefas a serem realizadas")
        return False
    return True

def mensagem_entrada (mensagem):
    """
    Solicita ao usuário a entrada de uma informação em formato de string. Caso o usuário tente digitar um número ou booleano
    recebe uma mensagem de erro.
    :param mensagem: mensagem com os dados solicitados ao usuário
    :return: retorna o texto válido digitado pelo usuário
    """
    while True:
        texto = (input(mensagem))
        if texto.isnumeric():
            print("Ops, parece que você não digitou uma palavra válida. Tente novamente.")
        else:
            return texto

def numero_entrada (numero_digitado):
    """
    Solicita ao usuário a entrada de uma informação em formato de número inteiro. Caso o usuário tente digitar uma string ou booleano,
    recebe uma mensagem de erro.
    :param numero_digitado: mensagem com o valor solicitado ao usuário.
    :return: retorna o número digitado pelo usuário.
    """
    while True:
        try:
            numero = int(input(numero_digitado))
            return numero
        except ValueError:
            print("Ops, parece que você não digitou um número válido. Tente novamente.")

tarefa = carregar_dados()
while True:
    op = menu()

    if op == 1:
        op1 = sobre()

    elif op == 2:
        if sair():
            ler_dados(tarefa)
            break

    elif op == 3:
        organizacao = numero_entrada("Digite o número de tarefas para este dia: ")
        nome_tarefa = adicionar(organizacao)

        if not nome_tarefa:
            continue
        for i in range(1, organizacao + 1):
            nome_tarefa = input("Digite o nome da tarefa que você precisa realizar: ")
            cadastro_tarefas = {
                "nome": nome_tarefa,
                "status": False,
                "historico": [],
                }
            tarefa.append(cadastro_tarefas)
            print(f"Parabéns! A {i}º tarefa foi cadastrada e se chama {nome_tarefa}.\n")
            ler_dados(tarefa)

    elif op == 4:
        if not confirmar_tarefa_cadastrada(tarefa):
            continue
        op4 = lista(tarefa)

    elif op == 5:
        if not confirmar_tarefa_cadastrada(tarefa):
            continue
        modificar_tarefa_nome = mensagem_entrada("Digite o nome da tarefa a ser atualizada: ")
        modificar_tarefa = pesquisar_tarefa(modificar_tarefa_nome, tarefa)

        if modificar_tarefa is not None:
            print("O que você deseja modificar? ")
            modificar = numero_entrada("1. nome\n2. status\n3. ambos\nDigite a opção desejada: ")
            if modificar == 1 or modificar == 3:
                modificar_tarefa["nome"] = mensagem_entrada("Digite o novo nome da tarefa: "                )

            if modificar == 2 or modificar == 3:
                print("1. Concluída")
                print("2. Pendente")

                opcao_status = numero_entrada("Escolha o novo status: ")

                if opcao_status == 1:
                    modificar_tarefa["status"] = True
                elif opcao_status == 2:
                    modificar_tarefa["status"] = False

            print("Tarefa atualizada com sucesso.\n")
            data_mudanca = datetime.date.today()

            entrada_atualizacao = {
                "data": data_mudanca.strftime("%d/%m/%Y"),
                "nome": modificar_tarefa["nome"],
                "status": modificar_tarefa["status"]
            }
            modificar_tarefa["historico"].append(entrada_atualizacao)
            ler_dados(tarefa)

    elif op == 6:
        if not confirmar_tarefa_cadastrada(tarefa):
            continue
        remover_tarefa = mensagem_entrada("Digite o nome da tarefa a ser removida: ")
        remover_tarefa_nome = pesquisar_tarefa(remover_tarefa, tarefa)

        if remover_tarefa_nome is not None:
            tarefa.remove(remover_tarefa_nome)
            print(f"Tarefa {remover_tarefa_nome['nome']} removida com sucesso!\n")
            ler_dados(tarefa)

    elif op == 7:
        if not confirmar_tarefa_cadastrada(tarefa):
            continue
        print("*"*5, "Consulta de tarefas", "*"*5)
        for i, tarefas in enumerate(tarefa):
            print(f"Tarefa {i + 1}: {tarefas['nome']}\n")
            status = "Concluída" if tarefas ["status"] else "Pendente"
            print(f"Status: {status}\n")
            if not tarefas["historico"]:
                print("Histórico: Não há alterações\n")
            else:
                print("Histórico:")

                for item in tarefas["historico"]:
                    status = "Concluída" if item["status"] else "Pendente"

                    print(
                        f"Data: {item['data']} | "
                        f"Nome: {item['nome']} | "
                        f"Status: {status}"
                    )

                print()

    else:
        print("Informação digitada incorreta. Confira o comando digitado.")

print("Obrigado(a) por usar o meu programa de organização")