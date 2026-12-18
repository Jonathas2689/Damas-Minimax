from rich import print
from rich.table import Table
from rich.console import Console
import sys

tab = []
colunas = ('A','B','C','D','E','F','G','H')
P_J = "[blue]●[/blue]"
P_M = "[red]●[/red]"
D_J = "[bright_cyan]●[/bright_cyan]"
D_M = "[orange_red1]●[/orange_red1]"
quant_pA = [12] #São listas, pois a lista ocupa o mesmo espaço de memória quando definida igual a outra 
quant_pV = [12]

rodada = 1
if rodada%2==0:
    jogador_vez = (P_J,D_J)  
    pecas_comer = quant_pV #Motivo da linha 12 exemplificado aqui
else: 
    jogador_vez = (P_M,D_M)
    pecas_comer = quant_pA

sinal = lambda x: (x>0) - (x<0)
pecas_caminho = lambda y1,x1,y2,x2: [(y2-i*sinal(y2-y1),x2-i*sinal(x2-x1)) for i in range(min(abs(y2-y1),abs(x2-x1)))]
#pecas_redor = lambda y,x: tuple(*[((y+i,x+i),(y-i,x+i)) for i in (-1,1)])

def gera_tabuleiro():

    for y in range(8):
        tab.insert(y,[])
        for x in range(8):
            if (x+y)%2!=0:
                c = "rgb(65,65,65)"
                if y <= 2:
                    p = P_M
                elif y >= 5:
                    p = P_J
                else:
                    p = " "

            else:
                c = "grey30"
                p = " "
            tab[y].append([c,p])
    
    return tab

def mostrar_tabuleiro(tabuleiro):

    console = Console()
    tabela = Table(show_header=False, show_lines=True, box=None, padding=0)

    for i_linhaY,linhaY in enumerate(tabuleiro):
        v = [str(len(tabuleiro)-i_linhaY)]

        for i_linhaX,linhaX in enumerate(linhaY):
            v.append(f"[on {linhaX[0]} ]{linhaX[1]} [/]")

        tabela.add_row(*v)

    tabela.add_row('  ',*colunas)
    if rodada%2==0:
        print("Vez do jogador","[blue]AZUL[/blue]")
    else:
        print("Vez do jogador","[red]VERMELHO[/red]")
    console.print(tabela)

def ler_jogada():

    while True:
        y1=x1=y2=x2 = None

        jogada = input("Digite a jogada: ").upper().strip()
        if jogada == "QUIT": sys.exit()
        
        try:
            c1,c2 = jogada.split()
            if not len(c1) == len(c2) == 2: raise ValueError()

            for i,c in enumerate([c1,c2]):
                if c[0] in colunas and int(c[1]) in range(1,9):
                    if i == 0: x1,y1 = c 
                    else: x2,y2 = c
                
                elif c[1] in colunas and int(c[0]) in range(1,9):
                    if i == 0: y1,x1=c 
                    else: y2,x2 = c

                else: raise ValueError()
        
        except ValueError: print("Coordenada inválida. Tente novamente"); continue
        
        return int(y1),x1,int(y2),x2
        


def validar_jogada(y1,x1,y2,x2):

    try:
        
        if tab[y2][x2][1] != " ": raise ValueError()
            
        if tab[y1][x1][1] == jogador_vez[0]:
            if not ((y1-y2 == ((rodada%2==0) - (rodada%2!=0)) and abs(x2-x1) == 1) or 
                    (abs(y1-y2) == 2 and abs(x2-x1) == 2 and 
                     not tab[y2-sinal(y2-y1)][x2-sinal(x2-x1)][1] in (*jogador_vez," "))
                    ): raise ValueError()
            # Verifica se a diferença no tabuleiro é de 1 ou 2, se for 2 tem que ter uma peça na direção oposta, caso contrario, ValueError.

        elif tab[y1][x1][1] == jogador_vez[1]:
            if abs(y1-y2)==abs(x1-x2)!=0 and not tab[y2][x2][1] in jogador_vez:
                count_p = 0
                
                for yi,xi in pecas_caminho(y1,x1,y2,x2):
                    if tab[yi][xi][1] in jogador_vez or count_p >= 2: raise ValueError()
                    elif tab[yi][xi][1] != " ": 
                        count_p+=1
                        if tab[yi+sinal(y2-y1)][xi+sinal(x2-x1)][1] != " ": raise ValueError()
            else: raise ValueError()

        else: raise ValueError()

    except ValueError:
        print("Jogada inválida. Tente novamente")
        return False
    except UnboundLocalError: pass
    return True

def realizar_jogada(Coordenadas):

    global rodada
    global pecas_comer
    y1,x1,y2,x2 = Coordenadas
    while True:

        x1 = colunas.index(x1)
        x2 = colunas.index(x2)
        y1 = 8-y1
        y2 = 8-y2
        Dir_X = sinal(x2-x1)
        Dir_Y = sinal(y2-y1)

        if validar_jogada(y1,x1,y2,x2):
          
            if tab[y1][x1][1] == jogador_vez[1]:
                for yi,xi in pecas_caminho(y1,x1,y2,x2):
                    if not tab[yi][xi][1] in (*jogador_vez," "):
                        tab[yi][xi][1] = " "
                        pecas_comer[0] -= 1

            if tab[y1][x1][1] == jogador_vez[0]:
                if not tab[y2-Dir_Y][x2-Dir_X][1] in (*jogador_vez," "):
                    tab[y2-Dir_Y][x2-Dir_X][1] = " "
                    pecas_comer[0] -= 1

            if y2 == 7*(rodada%2!=0):
                tab[y1][x1][1] = jogador_vez[1]

            tab[y2][x2][1] = tab[y1][x1][1]
            tab[y1][x1][1] = " "
                                            
            rodada+=1
            mostrar_tabuleiro(tab)
            break

        else:
            y1,x1,y2,x2 = ler_jogada(); continue

    
tab = gera_tabuleiro()
mostrar_tabuleiro(tab)
while quant_pA[0] != 0 and quant_pV[0] != 0:
    if rodada%2==0:
        jogador_vez = (P_J,D_J)  
        pecas_comer = quant_pV
    else: 
        jogador_vez = (P_M,D_M)
        pecas_comer = quant_pA
        
    realizar_jogada(ler_jogada())