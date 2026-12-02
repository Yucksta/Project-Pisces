import math as m
import string
board = []
score = [0, 0]


for r in range(6):
    board.append([])


for r in range(len(board)):
    for _ in range(7):
        board[r].append(0)


def clear():
    for r in range(len(board)):
        for c in range(len(board[r])):
            board[r][c] = 0


def verify(plr, pos):
    status = 0
    for i in range(len(board) - 1, -1, -1):
        if board[i][pos] == 0:
            status = 1
            break
    return status


def place(plr, pos):
    for i in range(len(board) - 1, -1, -1):
        if board[i][pos] == 0:
            board[i][pos] = plr
            break


def view():
    for x in range(len(board)):
        for y in range(len(board[0])):
            if board[x][y] == 0:
                print("| |", end="")
            elif board[x][y] == 1:
                print("|░|", end="")
            elif board[x][y] == 2:
                print("|▓|", end="")
        print(" ")
    print("|1||2||3||4||5||6||7|\n---------------------\n")


def check(plr):
    win = False
    for r in range(len(board)):
        if win == False:
            for c in range(len(board[r])):
                if board[r][c] == plr:
                    st = 0
                    for i in range(3):
                        if c > 2 and board[r][c - (i + 1)] == plr:
                            st += 1
                    if st == 3:
                        win = True
                        break
                    st = 0
                    for i in range(3):
                        if r > 2 and board[r - (i + 1)][c] == plr:
                            st += 1
                    if st == 3:
                        win = True
                        break
                    st = 0
                    for i in range(3):
                        if c > 2 and r > 2 and board[r - (i + 1)][c - (i + 1)] == plr:
                            st += 1
                    if st == 3:
                        win = True
                        break
                    st = 0
                    for i in range(3):
                        if r > 2 and c < 3 and board[r - (i + 1)][c + (i + 1)] == plr:
                            st += 1
                    if st == 3:
                        win = True
                        break
    if win == True:
        view()
        clear()
        score[plr - 1] += 1
        print("Player " + str(plr) + " Connected 4! Restarting game...\nScore: (" + str(score[0]) + " - " + str(score[1]) + ")\n\n")
           
while True:
    check(2)
    view()
    stuck = True
    while stuck == True:
        a = int(input("Player 1 (░), its your turn. (1-7): "))
        a -= 1
        if a > 6 or a < 0:
            clear()
            view()
        elif verify(1, a) == 0:
            print("Invalid move, try again.")
        elif verify(1, a) == 1:
            place(1, a)
            stuck = False
    check(1)
    view()
    stuck = True
    while stuck == True:
        a = int(input("Player 2 (▓), its your turn. (1-7): "))
        a -= 1
        if a > 6 or a < 0:
            clear()
            view()
        elif verify(2, a) == 0:
            print("Invalid move, try again.")
        elif verify(2, a) == 1:
            place(2, a)
            stuck = False