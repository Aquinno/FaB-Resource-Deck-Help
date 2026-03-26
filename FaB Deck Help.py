import random
import time
import sys

n_cartas_play = 0
custo_turno = 0
intel_hero = 0
pode_play_azul = False
deck_size = 40
red = 0
yel = 0
blu = 0
red_escolha = 0
blu_escolha = 0
ok = 0
falha = 0
eficiente = 0
ineficiente = 0
brickado = 0
efi = 0
brick = 0
new_red = 0
new_blue = 0
new_score = 0
old_score = 0
first_otim = True
melhor_score = 0
rise_blue = False
quebra_loop = False
teste_final = False
contagem = 0
contagem_1 = 0

while (True): #intel_hero
    intel_hero = int(input("Digite o intelecto do seu herói: "))
    if (intel_hero >= 3 and intel_hero <= 7) or intel_hero == 67:
        if intel_hero == 67:
            print("!!!!!!!!!!!!!!!  SIX ... SEVEN  !!!!!!!!!!!!!!")
            time.sleep(2)
            sys.exit()
        else:
            break
    else:
        print("Valor inválido. O Intelecto do herói deve ser entre 3 e 7.")
        print("...")
        print("...")
        continue

while (True): #n_cartas_play
    n_cartas_play = int(input("Digite o número de cartas que dará Play por turno: "))
    if n_cartas_play > 0 and n_cartas_play <= intel_hero: 
        break
    else:
        print("Valor inválido. O número de cartas deve ser entre 1 e o intelecto do herói.")
        print("...")
        print("...")
        continue

while (True): #custo_turno
    custo_turno = int(input("Digite o custo médio por turno: "))
    if custo_turno >= 0 and custo_turno <= 12:
        break
    else:
        print("Valor inválido. O custo médio por turno deve ser entre 0 e 12.")
        print("...")
        print("...")
        continue
    

#Funções

def montar_deck():
        if custo_turno > 0 and custo_turno <= 3:
            return 32, 8
        elif custo_turno > 3 and custo_turno <= 6: 
            return 18, 22
        elif custo_turno > 6 and custo_turno <= 9:
            return 14, 26
        elif custo_turno > 9 and custo_turno <= 12:
            return 10, 30

def simular_mao(blu, intel_hero, n_cartas_play, custo_turno, deck_size, pode_play_azul):
    red_mao = 0
    blu_mao = 0
    total = deck_size
    blu_teste = blu
    
    for _ in range(intel_hero):
        if random.random() * total < blu_teste:
            blu_mao += 1
            total -= 1
            blu_teste -= 1
        else:
            red_mao += 1
            total -= 1
            
    reds_jogados = min(red_mao, n_cartas_play)
    blues_jogados = n_cartas_play - reds_jogados
    reds_restantes = red_mao - reds_jogados
    blues_restantes = blu_mao - blues_jogados
    recurso = (reds_restantes * 1) + (blues_restantes * 3)
    
    if recurso < custo_turno:
        return "brickado"
    else:
        return "eficiente"

def simular_varias_maos(blu, intel_hero, n_cartas_play, custo_turno, deck_size, pode_play_azul,):
    efi = 0
    brick = 0
    qtd_simulacoes = 1000
    
    for _ in range(qtd_simulacoes):
        resultado = simular_mao(blu, intel_hero, n_cartas_play, custo_turno, deck_size, pode_play_azul)
        if resultado == "eficiente":
            efi += 1
        else:
            brick += 1
            
    return efi, brick

def calcular_score(efi, brick, melhor_score):
    total = efi + brick
    bons = efi
    new_efi = 0
    new_brick = 0
    if bons / total > melhor_score:
        best_scr = bons / total
    else:
        best_scr = melhor_score
    return (bons/total), best_scr, new_efi, new_brick

def mudar_proporcao(score, red, blu, first_otim, old_score, rise_blue, contagem_1, deck_size):
    print("Otimizando o deck para melhorar a eficiência...")

    count = contagem_1 + 1
    if first_otim:

        if score < 0.85:
            red -= 1
            blu += 1
            return red, blu, False, True, False, count

        elif score > 0.92:
            red += 1
            blu -= 1
            return red, blu, False, False, False, count

        else:
            if score < 0.88:
                red -= 1
                blu += 1
                return red, blu, False, True, False, count
            else:
                red += 1
                blu -= 1
                return red, blu, False, False, False, count

    else:
        diferenca = abs(score - old_score)

        if diferenca < 0.001:
            return red, blu, False, rise_blue, True, count

        if score > old_score:
            if rise_blue:
                red -= 1
                blu += 1
                return red, blu, False, True, False, count
            else:
                red += 1
                blu -= 1
                return red, blu, False, False, False, count

        else:
            if rise_blue:
                red += 1
                blu -= 1
                return red, blu, False, False, False, count
            else:
                red -= 1
                blu += 1
                return red, blu, False, True, False, count
#Analisar custo médio pra afunilar o script.

if custo_turno == 0:
    print("Com um custo médio de 0 por turno, você pode jogar todas as suas cartas sem restrições.")
else:
    red, blu = montar_deck()

    efi, brick = simular_varias_maos(blu, intel_hero, n_cartas_play, custo_turno, deck_size, pode_play_azul)
    score = efi / (efi + brick)

    melhor_score = score
    melhor_red = red
    melhor_blu = blu

    print("Primeira bateria de testes concluída. \\Turnos eficientes em 1000 tentativas:", round(score * 100, 2), "%")
    print("...")
    print(f"Proporção Utilizada: Red: {red} || Blue: {blu}")
    print("...")
    print("Novo teste em 3 segundos...")
    time.sleep(3)

    tentativas = 0
    melhor_valido = 0
    melhor_valido_red = red
    melhor_valido_blu = blu

    while tentativas < 50:
        tentativas += 1

        old_score = score

        if score < 0.85:
            blu += 1
            red -= 1
        else:
            red += 1
            blu -= 1

        if blu <= 0 or red <= 0 or blu >= deck_size or red >= deck_size:
            break

        efi, brick = simular_varias_maos(blu, intel_hero, n_cartas_play, custo_turno, deck_size, pode_play_azul)
        score = efi / (efi + brick)

        print(f"Tentativa {tentativas}: {red} red | {blu} blu → {round(score*100,2)}%")

        if 0.85 <= score <= 0.92:
            if score > melhor_valido:
                melhor_valido = score
                melhor_valido_red = red
                melhor_valido_blu = blu

        if score > melhor_score:
            melhor_score = score
            melhor_red = red
            melhor_blu = blu
        else:
            print("Piorou, voltando...")
            break

    print("\n======================")

    if melhor_valido > 0:
        print("Proporção ideal encontrada dentro do intervalo!")
        print("Turnos eficientes:", round(melhor_valido * 100, 2), "%")
        print(f"Proporção: Red: {melhor_valido_red} | Blue: {melhor_valido_blu}")
    else:
        print("Não encontrou dentro de 85%-92%, melhor tentativa geral:")
        print("Turnos eficientes:", round(melhor_score * 100, 2), "%")
        print(f"Proporção: Red: {melhor_red} | Blue: {melhor_blu}")

    print("Encerrando em 10 segundos...")
    time.sleep(10)