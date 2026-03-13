WIDTH = 7
HEIGHT = 6
Plateau = [0] * ( WIDTH * HEIGHT)


def addPiece(col,Player):
    row = HEIGHT - 1
    while Plateau[row * WIDTH + col] != 0 :
        row -=1

    if row >= 0 :
        Plateau[row * WIDTH + col] = Player

def AfficherPlateau():
    for row in range(HEIGHT):
        for col in range(WIDTH):
            print(Plateau[row * WIDTH + col], end=" ")
        print()
    print()
    print()

def verif_horizontal(Player):
    for row in range(HEIGHT-1,-1,-1):
        for col in range(WIDTH):
            if col + 3 < WIDTH :
                if  Plateau[row * WIDTH + col] == Player   and \
                    Plateau[row * WIDTH + col+1] == Player and \
                    Plateau[row * WIDTH + col+2] == Player and \
                    Plateau[row * WIDTH + col+3] == Player :
                    return True
def verif_vertical(Player):
    for row in range(HEIGHT-1,-1,-1):
        for col in range(WIDTH):
            if row - 3 >= 0 :
                if  Plateau[row * WIDTH + col] == Player   and \
                    Plateau[(row-1) * WIDTH + col] == Player and \
                    Plateau[(row-2) * WIDTH + col] == Player and \
                    Plateau[(row-3) * WIDTH + col] == Player :
                    return True
def verif_diagonale(Player):
    for row in range(HEIGHT-1,-1,-1):
        for col in range(WIDTH):
            if row - 3 >= 0 and col + 3 < WIDTH :
                if  Plateau[row * WIDTH + col] == Player   and \
                    Plateau[(row-1) * WIDTH + col+1] == Player and \
                    Plateau[(row-2) * WIDTH + col+2] == Player and \
                    Plateau[(row-3) * WIDTH + col+3] == Player :
                    return True
                
def verif_diagonale2(Player):
    for row in range(HEIGHT):
        for col in range(WIDTH):
            if row + 3 <= HEIGHT- 1 and col + 3 < WIDTH :
                if  Plateau[row * WIDTH + col] == Player   and \
                    Plateau[(row+1) * WIDTH + col+1] == Player and \
                    Plateau[(row+2) * WIDTH + col+2] == Player and \
                    Plateau[(row+3) * WIDTH + col+3] == Player :
                    return True

def ConditionDeVictoire(Player):
    if verif_vertical(Player)   or \
       verif_horizontal(Player) or \
       verif_diagonale(Player)  or \
       verif_diagonale2(Player) :
       return True
    
    return False
                  
def verif_input(col):
    invalide = True
    while invalide == True :
        if col <= WIDTH - 1 and col >= 0 :
            for row in range(HEIGHT - 1, -1, -1):
                if Plateau[row * WIDTH + col] == 0 :
                    invalide = False
                    return col
        
        col = int(input("Entrée invalide, rerentre une colonne : "))


def GameLoop():
    is_Win = False
    Player1 = 1
    Player2 = 2
    Current_Player = 0
    print(" Le Puissance 4 va commencer")
    print("Le joueur : ",Player1," commence")

    Current_Player = Player1
    AfficherPlateau()

    while is_Win == False :
        col = int(input("Sur quel colonne voulez vous jouez ? : "))
        col = verif_input(col)
        addPiece(col,Current_Player)
        AfficherPlateau()
        is_Win = ConditionDeVictoire(Current_Player)
        if is_Win == True :
            break
        Current_Player = 3 - Current_Player
        
        print("Au tour du Joueur : ", Current_Player," de jouer")
        AfficherPlateau()

    print("Le Joueur : ",Current_Player," a gagné !!!!")

GameLoop()


