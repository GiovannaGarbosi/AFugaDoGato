import os  # Biblioteca do sistema
import WConio2  # Biblioteca de controle de tela
import time  # Biblioteca de tempo
import sys
import random  # Biblioteca para codificacao

sys.stdout.reconfigure(encoding="utf-8")  # Suporte para caracteres especiais

azul = "\033[94m"  # Cores
roxo = "\033[95m"
verde = "\033[92m"
amarelo = "\033[93m"
vermelho = "\033[91m"
branco = "\033[97m"
reset = "\033[0m"
ARQUIVO_RANKING = "ranking.txt"
def carregar_ranking():
    ranking = []
    if not os.path.exists(ARQUIVO_RANKING):
        return ranking

    with open(ARQUIVO_RANKING, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            nome_jogador, texto_pontos = linha.strip().rsplit(",", 1)
            ranking.append((nome_jogador.strip(), int(texto_pontos.strip())))

    return ranking[:3]

def salvar_ranking(ranking):
    with open(ARQUIVO_RANKING, "w", encoding="utf-8") as arquivo:
        for nome_jogador, pontos in ranking[:3]:
            arquivo.write(f"{nome_jogador},{pontos}\n")
           
def atualizar_ranking(nome, score):
    ranking = carregar_ranking()
    ranking.append((nome, score))
    ranking.sort(key=lambda item: item[1], reverse=True)
    top3 = ranking[:3]
    salvar_ranking(top3)
    return top3
def exibir_ranking():
    os.system("cls")
    ranking = carregar_ranking()

    print(roxo + "╔" + "═" * 44 + "╗" + reset)
    print(roxo + "║" + amarelo + " " * 11 + "MAIORES PONTUAÇÕES" + " " * 15 + roxo + "║" + reset)
    print(roxo + "╠" + "═" * 44 + "╣" + reset)

    if not ranking:
        print(roxo + "║" + branco + " " * 7 + "Nenhuma pontuação registrada ainda" + " " * 3 + roxo + "║" + reset)
    else:
        for posicao, (nome_jogador, pontos) in enumerate(ranking[:3], start=1):
            linha_texto = f"{posicao}º - {nome_jogador}: {pontos} pts"
            print(roxo + "║ " + verde + linha_texto.ljust(43) + roxo + "║" + reset)

    print(roxo + "╚" + "═" * 44 + "╝" + reset)
    input(azul + "\n >> Pressione ENTER para voltar ao menu..." + reset)

def desenhar_gato(M, x, y):  # Funcao que desenha o gato na matriz
    M[y][x + 2] = roxo + "/"  # Desenha orelha
    M[y][x + 3] = "\\"
    M[y][x + 4] = "_"
    M[y][x + 5] = "/"
    M[y][x + 6] = "\\" + reset
    M[y + 1][x + 1] = roxo + "("  # Desenha rosto
    M[y + 1][x + 2] = " "
    M[y + 1][x + 3] = azul + "o" + roxo
    M[y + 1][x + 4] = "."
    M[y + 1][x + 5] = azul + "o" + roxo
    M[y + 1][x + 6] = " "
    M[y + 1][x + 7] = ")" + reset
    M[y + 2][x] = roxo + "█"  # Desenha corpo

    M[y + 2][x + 1] = "▀"
    M[y + 2][x + 2] = "█"
    M[y + 2][x + 3] = "▀"
    M[y + 2][x + 4] = "█" + reset


def desenhar_chao(M, linhas, colunas, passo):  # Funcao que desenha a pista andando
    for j in range(colunas):  # Percorre todas as colunas da ultima linha
        if (j + passo) % 4 < 2:  # Alterna os blocos para dar efeito de corrida
            M[linhas - 1][j] = "█"
        else:
            M[linhas - 1][j] = "░"


def jogar(nome):  # Funcao principal da partida
    linhas = 17  # Altura do cenario
    colunas = 55  # Largura do cenario
    chao = linhas - 4  # Altura onde o gato fica apoiado no chao
    x = 5  # Posicao horizontal fixa do gato
    y = chao  # Posicao vertical atual do gato
    pulando = 0  # 0 = no chao | 1 = subindo | 2 = descendo
    velocidade = 0.05  # Velocidade normal
    passo = 0  # Controla o movimento do chao e iteracoes
    score = 0  # Pontuacao do jogador
    fase = 1  # Fase atual do jogo

    mostrando_fase2 = False  # Banner para proxima fase
    banner_x = colunas
    banner_fase2 =  [  
        "█████  ███   ████ █████     ████ ",
        "█     █   █ █     █             █",
        "████  █████  ███  ████       ███ ",
        "█     █   █     █ █         █    ",
        "█     █   █ ████  █████     █████"
    ]
    # Desenhos dos obstaculos
    desenhos = {"poca": ["~~~"], "lata": ["[*]"], "pedra": [" o "]}

    # Desenhos dos novos obstaculos
    desenhos = {"poca": ["~~~"], "lata": ["[*]"], "pedra": [" o "]}
    # Obstaculos iniciais
    obstaculos = [[65, "poca"], [105, "lata"], [145, "pedra"]]
    proximo_tipo = "poca"
    # Posicoes iniciais dos peixinhos
    peixes = [
        [random.randint(80, 90), chao + 2],
        [random.randint(120, 130), chao + 2],
        [random.randint(160, 170), chao + 2],
    ]

    # Ordem dos obstaculos
    tipos = ["poca", "lata", "pedra"]
    indice_tipo = 0
    os.system("cls")  # Limpa a tela
    while True:  # Loop principal do jogo
        WConio2.gotoxy(0, 0)  # Volta o cursor para o inicio
        M = [[" "] * colunas for _ in range(linhas)]  # Limpa a matriz inteira
        if passo == 600:  # If pra mudar a fase
            fase = 2
            mostrando_fase2 = 1
            velocidade = 0.03
            obstaculos = []
            peixes = []  # Tira obstaculos da tela
        # Movimento do pulo
        if pulando == 1:
            y -= 1
            if y <= chao - 8:  # Pulo mais alto
                pulando = 2
        elif pulando == 2:
            y += 1
            if y >= chao:
                y = chao
                pulando = 0
        desenhar_chao(M, linhas, colunas, passo)

        if mostrando_fase2 == 1:
            banner_x -= 1  # Faz o banner andar
            for i in range(len(banner_fase2)):
                for j in range(len(banner_fase2[i])):
                    px = banner_x + j
                    py = 3 + i
                    letra = banner_fase2[i][j]
                    if letra != " " and 0 <= px < colunas and 0 <= py < linhas - 1:
                        M[py][px] = verde + letra + reset  # Desenha a letra na tela
            if banner_x == -35:  # Se o banner sair da tela
                mostrando_fase2 = 0
                obstaculos = [  # Volta os obstaculos
                    [65, "poca"],
                    [105, "lata"],
                    [145, "pedra"],
                ]
        # Movimentar obstaculos
        for obstaculo in obstaculos:
            obstaculo[0] -= 1
            if obstaculo[0] == -6:  # Soma +50 pontos quando passa pela tela
                score += 10
        # Movimentar peixinhos
        for peixe in peixes:
            peixe[0] -= 1
        # Remover peixes que sairam da tela
        peixes = [peixe for peixe in peixes if peixe[0] >= -3]
        # Remover obstaculos que sairam da tela
        obstaculos = [obstaculo for obstaculo in obstaculos if obstaculo[0] >= -6]

        # Criar novos obstaculos mantendo a distancia
        if obstaculos and obstaculos[-1][0] < colunas + 35:
            nova_posicao = obstaculos[-1][0] + 40
            obstaculos.append([nova_posicao, tipos[indice_tipo]])
            # criando novos peixinhos
            peixes.append([nova_posicao + random.randint(12, 28), chao + 2])

            indice_tipo = (indice_tipo + 1) % len(tipos)
        # Desenhar obstaculos
        for ox, tipo in obstaculos:
            desenho = desenhos[tipo]
            # Define a cor de cada obstaculo
            cor = azul
            if tipo == "lata":
                cor = amarelo
            elif tipo == "pedra":
                cor = branco
            altura = len(desenho)
            inicio_y = linhas - 1 - altura
            for i, linha_desenho in enumerate(desenho):
                for j, caractere in enumerate(linha_desenho):
                    px = ox + j
                    py = inicio_y + i
                    if caractere != " " and 0 <= px < colunas and 0 <= py < linhas - 1:
                        M[py][px] = cor + caractere + reset
       
        # Desenhar peixinhos
        for peixe_x, peixe_y in peixes:
            for j, caractere in enumerate("<><"):
                px = peixe_x + j
                if 0 <= px < colunas and 0 <= peixe_y < linhas - 1:
                    M[peixe_y][px] = amarelo + caractere + reset

                if 0 <= px < colunas:
                    M[peixe_y][px] = amarelo + caractere + reset
        desenhar_gato(M, x, y)
        tela = "═" * (colunas + 2) + "\n"

        for i in range(len(M)):
            tela += "║"
            for j in range(len(M[i])):
                tela += M[i][j]
            tela += "║"
            if i == 1:
                tela += f" {amarelo}SCORE: {score}{reset}"
            elif i == 2:
                tela += f" {branco}Jogador: {nome}{reset}"
            elif i == 3:
                tela += f" {verde}Fase: {fase}{reset}"
            tela += "\n"
        tela += "═" * (colunas + 2) + "\n"
        print(tela, end="")

        # Verificar coleta dos peixinhos
        for peixe in peixes[:]:
            peixe_x = peixe[0]
            peixe_y = peixe[1]
            if x <= peixe_x + 2 and x + 7 >= peixe_x and y <= peixe_y <= y + 2:
                score += 50
                peixes.remove(peixe)

        # Verificar colisao com obstaculos
        for ox, tipo in obstaculos:
            desenho = desenhos[tipo]
            largura_obstaculo = max(len(linha) for linha in desenho)
            altura_obstaculo = len(desenho)
            inicio_y = linhas - 1 - altura_obstaculo
            fim_y = inicio_y + altura_obstaculo - 1
            if (
                x <= ox + largura_obstaculo - 1
                and x + 7 >= ox
                and y <= fim_y
                and y + 2 >= inicio_y
            ):
                os.system("cls")
                print(vermelho + "\n GAME OVER! YOU LOSER!" + reset)
                print(amarelo + f" Pontuação final: {score}" + reset)
                atualizar_ranking(nome, score)
                input("\n Pressione ENTER para voltar ao menu...")
                return
        passo += 1
        time.sleep(velocidade)
        # Leitura do teclado
        if WConio2.kbhit():
            tecla = WConio2.getch()

            if tecla[0] == 224:
                direcao = WConio2.getch()
                if direcao[0] == 72 and pulando == 0:
                    pulando = 1
            elif tecla[0] == 119 or tecla[0] == 87:
                if pulando == 0:
                    pulando = 1
            elif tecla[0] == 32:
                if velocidade == 0.05:
                    velocidade = 0.03
                else:
                    velocidade = 0.01
            elif tecla[0] == 27:
                break


def menu():
    while True:
        os.system("cls")
        # Parte superior menu
        print(roxo + "╔" + "═" * 44 + "╗" + reset)
        print(roxo + "║" + " " * 44 + "║" + reset)
        # Titulo
        print(
            roxo
            + "║"
            + reset
            + azul
            + " " * 15
            + "A FUGA DO GATO"
            + " " * 15
            + reset
            + roxo
            + "║"
            + reset
        )
        print(
            roxo
            + "║"
            + branco
            + " " * 11
            + "A AVENTURA COMEÇA AQUI"
            + " " * 11
            + roxo
            + "║"
            + reset
        )
        print(roxo + "║" + " " * 44 + "║" + reset)
        print(roxo + "╠" + "═" * 44 + "╣" + reset)
        # Opcoes disponiveis
        print(roxo + "║" + " " * 44 + "║" + reset)
        print(
            roxo
            + "║"
            + verde
            + " " * 15
            + "[1] NOVO JOGO"
            + " " * 16
            + roxo
            + "║"
            + reset
        )
        print(roxo + "║" + " " * 44 + "║" + reset)
        print(
            roxo
            + "║"
            + amarelo
            + " " * 11
            + "[2] MAIORES PONTUAÇOES"
            + " " * 11
            + roxo
            + "║"
            + reset
        )

        print(roxo + "║" + " " * 44 + "║" + reset)
        print(
            roxo
            + "║"
            + vermelho
            + " " * 18
            + "[3] SAIR"
            + " " * 18
            + roxo
            + "║"
            + reset
        )
        print(roxo + "║" + " " * 44 + "║" + reset)
        # Moldura inferior
        print(roxo + "╚" + "═" * 44 + "╝" + reset)
        opcao = input(azul + "\n >> ESCOLHA UMA OPÇÃO: " + reset)
        match opcao:
            case "1":
                nome = input(verde + "\n >> DIGITE SEU NOME: " + reset)
                jogar(nome)
            case "2":
                exibir_ranking()
            case "3":
                print("Obrigado por jogar!!!")
                break
            case _:
                print("Opcao invalida!")


menu()
