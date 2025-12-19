import random
from tkinter import *

def disableBoard():
    for row in range(3):
        for col in range(3):
            buttons[row][col].config(state=DISABLED)

def nextTurn(row, col):
    global player, spaces, scores

    if buttons[row][col]["text"] == "":
        buttons[row][col].config(text=symbols[player])
        spaces -= 1

        res = checkWin()

        if res == "Tie":
            for row in range(3):
                for col in range(3):
                    buttons[row][col].config(bg="yellow")
            turnLabel.config(text="TIE, No WINNER !!")
            disableBoard()
            return

        if res != False:
            if res == "Omar":
                scores[0] += 1
                omarLabel.config(text=f"Omar : {scores[0]}")
            else:
                scores[1] += 1
                pcLabel.config(text=f"PC : {scores[1]}")

            turnLabel.config(text=f"The WINNER is ({res} !!!)")
            disableBoard()
            return

        if player == "Omar":
            player = "PC"
            turnLabel.config(text=f"{player}'s turn : {symbols[player]}")
            pcMove()

            res = checkWin()
            if res == "Tie":
                turnLabel.config(text="TIE, No WINNER !!")
                disableBoard()
                return

            if res != False:
                if res == "Omar":
                    scores[0] += 1
                    omarLabel.config(text=f"Omar : {scores[0]}")
                else:
                    scores[1] += 1
                    pcLabel.config(text=f"PC : {scores[1]}")

                turnLabel.config(text=f"The WINNER is ({res} !!!)")
                disableBoard()
                return

            player = "Omar"
            turnLabel.config(text=f"{player}'s turn : {symbols[player]}")



def checkWin():
    global spaces

    if buttons[0][0]["text"] == buttons[0][1]["text"] == buttons[0][2]["text"] != "":
        buttons[0][0].config(bg="green")
        buttons[0][1].config(bg="green")
        buttons[0][2].config(bg="green")
        return list(symbols.keys())[list(symbols.values()).index(buttons[0][1]["text"])]

    elif buttons[1][0]["text"] == buttons[1][1]["text"] == buttons[1][2]["text"] != "":
        buttons[1][0].config(bg="green")
        buttons[1][1].config(bg="green")
        buttons[1][2].config(bg="green")
        return list(symbols.keys())[list(symbols.values()).index(buttons[1][1]["text"])]

    elif buttons[2][0]["text"] == buttons[2][1]["text"] == buttons[2][2]["text"] != "":
        buttons[2][0].config(bg="green")
        buttons[2][1].config(bg="green")
        buttons[2][2].config(bg="green")
        return list(symbols.keys())[list(symbols.values()).index(buttons[2][1]["text"])]

    elif buttons[0][0]["text"] == buttons[1][0]["text"] == buttons[2][0]["text"] != "":
        buttons[0][0].config(bg="green")
        buttons[1][0].config(bg="green")
        buttons[2][0].config(bg="green")
        return list(symbols.keys())[list(symbols.values()).index(buttons[1][0]["text"])]

    elif buttons[0][1]["text"] == buttons[1][1]["text"] == buttons[2][1]["text"] != "":
        buttons[0][1].config(bg="green")
        buttons[1][1].config(bg="green")
        buttons[2][1].config(bg="green")
        return list(symbols.keys())[list(symbols.values()).index(buttons[1][1]["text"])]

    elif buttons[0][2]["text"] == buttons[1][2]["text"] == buttons[2][2]["text"] != "":
        buttons[0][2].config(bg="green")
        buttons[1][2].config(bg="green")
        buttons[2][2].config(bg="green")  
        return list(symbols.keys())[list(symbols.values()).index(buttons[1][2]["text"])]

    elif buttons[0][0]["text"] == buttons[1][1]["text"] == buttons[2][2]["text"] != "":
        buttons[0][0].config(bg="green")
        buttons[1][1].config(bg="green")
        buttons[2][2].config(bg="green")
        return list(symbols.keys())[list(symbols.values()).index(buttons[1][1]["text"])]

    elif buttons[0][2]["text"] == buttons[1][1]["text"] == buttons[2][0]["text"] != "":
        buttons[0][2].config(bg="green")
        buttons[1][1].config(bg="green")
        buttons[2][0].config(bg="green")
        return list(symbols.keys())[list(symbols.values()).index(buttons[1][1]["text"])]

    elif spaces == 0:
        return "Tie"
    
    else: 
        return False


def newGame():
    global player, symbols, signs, spaces

    spaces = 9

    player = random.choice(players)

    signs = ["X", "O"]
    random.shuffle(signs)

    symbols = {
        players[0] : signs[0],
        players[1] : signs[1]
    }

    turnLabel.config(text=f"{player}'s turn : {symbols[player]}")

    for row in range(3):
        for col in range(3):
            buttons[row][col].config(text="", bg="SystemButtonFace", state=NORMAL)

    if player == "PC":
        pcMove()
        player = "Omar"
        turnLabel.config(text=f"{player}'s turn : {symbols[player]}")        


def pcMove():
    global spaces

    randomRow = random.randint(0, 2)
    randomRCol = random.randint(0, 2)
    while(buttons[randomRow][randomRCol]["text"] != ""):
        randomRow = random.randint(0, 2)
        randomRCol = random.randint(0, 2)
    
    buttons[randomRow][randomRCol]["text"] = symbols["PC"]
    spaces -= 1

spaces = 9

buttons = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]

scores = [0, 0]

players = ["Omar", "PC"]
player = random.choice(players)

signs = ["X", "O"]
random.shuffle(signs)

symbols = {
    players[0] : signs[0],
    players[1] : signs[1]
}

window = Tk()

icon = PhotoImage(file='icon.png')
window.iconphoto(True, icon)

window.title("X-O Game")

window_w = 750
window_h = 700
window.resizable(False, False)

window.update_idletasks()
screen_w = window.winfo_screenwidth()
screen_h = window.winfo_screenheight()

x = int((screen_w / 2) - (window_w / 2))
y = int((screen_h / 2) - (window_h / 2))
window.geometry(f"{window_w}x{window_h}+{x}+{y}")

window.grid_rowconfigure(0, weight=1)
window.grid_rowconfigure(1, weight=1)
window.grid_columnconfigure(0, weight=1)

upperFrame = Frame(window)
lowerFrame = Frame(window)

upperFrame.grid_rowconfigure(0, weight=1)
upperFrame.grid_rowconfigure(1, weight=1)
upperFrame.grid_rowconfigure(2, weight=1)
upperFrame.grid_columnconfigure(0, weight=1)

lowerFrame.grid_rowconfigure(0, weight=1)
lowerFrame.grid_rowconfigure(1, weight=1)
lowerFrame.grid_rowconfigure(2, weight=1)
lowerFrame.grid_columnconfigure(0, weight=1)
lowerFrame.grid_columnconfigure(1, weight=1)
lowerFrame.grid_columnconfigure(2, weight=1)

upperFrame.grid(row=0, column=0, sticky='nsew')
lowerFrame.grid(row=1, column=0, sticky='nsew')



scoreFrame = Frame(upperFrame)
scoreFrame.grid_columnconfigure(0, weight=1)
scoreFrame.grid_columnconfigure(1, weight=1)
scoreFrame.grid_rowconfigure(0, weight=1)
scoreFrame.grid(row=0, column=0, sticky='ew')

omarLabel = Label(scoreFrame, text=f"Omar : {scores[0]}", font=("consolas", 20, "bold"))
pcLabel = Label(scoreFrame, text=f"PC : {scores[1]}", font=("consolas", 20, "bold"))

omarLabel.grid(row=0, column=0, sticky='w', padx=20)
pcLabel.grid(row=0, column=1, sticky='e', padx=20)

turnLabel = Label(upperFrame, text=f"{player}'s turn : {symbols[player]}", font=("consolas", 25, "bold"))
turnLabel.grid(row=1, column=0)

restartBtn = Button(upperFrame, text="Restart Game", relief='groove', font=("Ink Free", 20, "bold"), command=newGame, border=2)
restartBtn.grid(row=2, column=0, sticky='ew', padx=10)

for row in range(3):
    for col in range(3):
        buttons[row][col] = Button(lowerFrame, text="", font=('consolas', 25), width=3, command=lambda row = row, col = col: nextTurn(row, col))
        buttons[row][col].grid(row = row, column = col, sticky='nsew', padx=10, pady=5)

if player == "PC":
    pcMove()
    player = "Omar"
    turnLabel.config(text=f"{player}'s turn : {symbols[player]}")        
       
window.mainloop()