nomes = []
idades = []
sexos = []
cursos = []
periodos = []
sabe_py = []
sabe_excel = []
disponibilidade_hr = []
classificacao = []




def quadrado_de(x):
    return x * x


quadrado_de(4)




def cadastrar_candidato():
    nome = input("digite seu nome completo :").strip().lower()
    while nome == "":
        print("nome não pode está vazio ")
        nome = input("digite seu nome completo :").strip().lower()

    idade = int(input('digite sua idade : '))
    while idade <= 0  :
        print("idade invalida, o valor deve ser maior que 0: ")
        idade = input('digite sua idade : ').strip()

    sexo = input('qual seu sexo? ').strip()

    curso = input('qual seu curso? ').strip()
    while len(curso) < 3:
        print("o curso deve conter mais de 3 letras ")
        curso = input('qual seu curso? ').strip()

    periodo = int(input("qual seu periodo do curso? ").strip())
    while periodo < 1 or periodo > 10:
        print('periodo invalido por favor digite um numero de 1 a 10')
        periodo = int(input("qual seu periodo do curso? ").strip())






    python = input('possui conhecimento em python? (sim|não): ').lower().strip()
    while python not in ['sim', 'não', 'nao']:
        print('resposta invalida tente novamente com sim ou não')
        python = input('possui conhecimento em python (sim|não): ').lower().strip()

    excel = input('possui conhecimento em excel?(sim|não)').lower().strip()
    while excel not in ['sim', 'não', 'nao']:
        print('resposta invalida tente novamente com sim ou não')
        excel = input('possui conhecimento em excel?(sim|não)').lower().strip()

    disp_hr = input('possui disponibilidad de horario?(sim|não) ').lower().strip()
    while disp_hr not in ['sim', 'não', 'nao']:
        print('resposta invalida tente novamente com sim ou não')
        disp_hr = input('possui disponibilidade de horario?(sim|não)').lower().strip()






    if idade >= 18 and python == "sim" and disp_hr == "sim":
        resultado = "aprovado"
    elif python == "sim" or excel == "sim":
        resultado = "perfil em analise"
    elif python != "sim" and disp_hr != "não":
        resultado = " não aprovado"
    else:
        resultado = "perfil em analise"
    nomes.append(nome)
    idades.append(idade)
    sexos.append(sexo)
    cursos.append(curso)
    periodos.append(periodo)
    sabe_py.append(python)
    sabe_excel.append(excel)
    disponibilidade_hr.append(disp_hr)
    classificacao.append(resultado)

    print('seu cadastro foi concluido abaixo verifique sua classifição: ')
    print("sua classifição é: ", resultado)


def lista_dos_candidatos():
    if len(nomes) == 0:
        print("nenhum úsuario cadastrado")
        return
    for i in range(len(nomes)):
        print("\nCandidato", i + 1)
        print("Nome:", nomes[i])
        print("Classificação:", classificacao[i])
    excluir = input("deseja remover algum candidato? ").strip()
    if excluir == "sim":
        delete = input("qual o nome do candidato?").lower()
        if delete in nomes:
            exclu=nomes.index(delete)
            del nomes[exclu]
            del(classificacao[exclu])
            del(idades[exclu])
            del(sexos[exclu])
            del(cursos[exclu])
            del(periodos[exclu])
            del(sabe_py[exclu])
            del(sabe_excel[exclu])
            del disponibilidade_hr[exclu]
            print('candidato removido com sucesso')
    else:
        print("nenhum candidato removido")


class Classificacao:
    pass


def buscar_candidatos():
    busca = input("digite o nome do candidato: ").lower()
    if busca in nomes:
        i= nomes.index(busca)
        print("\nCandidato encontrado ")
        print('nome: ', nomes[i])
        print('idade: ', idades[i])
        print('classificação: ', classificacao[i])
    else:
        print("nenhum candidato encontrado")

def mostra_aprovados():
    for i in range(len(nomes)):
        if classificacao[i] == "aprovado":
            print(nomes[i])


def relatorio_final():
    total = len(nomes)
    aprovado = 0
    analise = 0
    reprovado = 0

    for i in classificacao:
        if i == "aprovado":
            aprovado += 1
        elif i == "perfil em analise":
            analise += 1
        else:
            reprovado += 1

    print("\nRelatorio final ")
    print("o número total de candidatos é: ", total)
    print('o número de candidadtos aprovados é: ', aprovado)
    print("o número de candidadatos reprovados é: ", reprovado)

    if total > 0:  # candidato mais velho
        mais_velho = max(idades)
        posicao = idades.index(mais_velho)
        print('o candidato mais velho é: ', nomes[posicao])

        media = sum(idades) //total
        print('a média das idades dos candidadatos é :', media)

        print('\nNomes em maiusculo: ')
        for nome in nomes:
            print(nome.upper())


while True:

    print("\n ########## MENU PRINCIPAL ###########")
    print("1-Cadastrar candidato")
    print("2-Lista dos candidadatos")
    print("3-buscar candidato")
    print("4-mostrar candidadatos aprovados")
    print("5-Exibir relatorio final")
    print("6-Sair")

    opcao = input('escolha uma opção de 1 a 6: ')

    if opcao == "1":
        cadastrar_candidato()

    elif opcao == "2":
        lista_dos_candidatos()

    elif opcao == '3':
        buscar_candidatos()

    elif opcao == "4":
        mostra_aprovados()

    elif opcao == '5':
        relatorio_final()

    elif opcao == '6':
        print("encerrando sistema,obrigada por vir (=...")
        break
    else:
        print('opção invalida')