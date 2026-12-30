#from moveset import Moveset 
from creatures import Creatures 
from creatures import ADV
from creatures import creature_creator 
from move_analize import move_analize
from time import sleep
from random import randint


LB = "\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n" #LB = Line_Break


def battle(Trainer1, Trainer2, IA = [False, False]):

    '''
    Gerencia a batalha e seus pormenores
        1:trocar de pokemon
        2:analisar SPD do pokemon ativo, o mais rápido ataca primeiro, após isso, volta ao loop de batalha
        3:efeitos de campo ocorrem
        4:quando pokemon morrer, disponibiliza ação de troca
    '''

   #Define pokemon ativo de cada treinador
    Trainer1 = creature_creator(Trainer1)
    Trainer2 = creature_creator(Trainer2)
    Curr_Pokemon1 = next(iter(Trainer1))
    Curr_Pokemon2 = next(iter(Trainer2))

    while True:

        #Define o modo de input
        if IA[0]:
            Operation1 = ia_input(Trainer1,Curr_Pokemon1)
        else:
            Operation1 = player_input(Trainer1,Curr_Pokemon1)
        if IA[1]:
            Operation2 = ia_input(Trainer2,Curr_Pokemon2)
        else:
            Operation2 = player_input(Trainer2,Curr_Pokemon2)

        print(Operation1)
        print(Operation2)

        #Gerencia prioridade de troca e ordem de ação
        if Operation1[0] == "Swap":
            Curr_Pokemon1 = Operation1[1]
        if Operation2[0] == "Swap":
            Curr_Pokemon2 = Operation2[1]
        if Operation1[0] == "Action" and Operation2[0] == "Action":
            Speed_Comparation = Trainer1[Curr_Pokemon1]["Stats"]["SPD"] - (Trainer2[Curr_Pokemon2]["Stats"]["SPD"] + (randint(0,1) / 10))
            if Speed_Comparation >= 0:
                move_analize(Curr_Pokemon1,Curr_Pokemon2,Trainer1,Trainer2,Operation1[1])
                move_analize(Curr_Pokemon2,Curr_Pokemon1,Trainer2,Trainer1,Operation2[1])
            if Speed_Comparation < 0:
                move_analize(Curr_Pokemon2,Curr_Pokemon1,Trainer2,Trainer1,Operation2[1])
                move_analize(Curr_Pokemon1,Curr_Pokemon2,Trainer1,Trainer2,Operation1[1])
        if Operation1[0] == "Action" and Operation2[0] != "Action":
            move_analize(Curr_Pokemon1,Curr_Pokemon2,Trainer1,Trainer2,Operation1[1])
        if Operation1[0] != "Action" and Operation2[0] == "Action":
            move_analize(Curr_Pokemon2,Curr_Pokemon1,Trainer2,Trainer1,Operation2[1])
            print()


def ia_input(Trainer,Curr_Pokemon):
    return ["Swap","Bosom"]


def player_input(Trainer,Curr_Pokemon):

    '''
    Retorna uma lista cujo:
        [0] é a natureza da ação
        [1] é o nome do pokemon/movimento 
    '''

    while True:
        sleep(3)
        Choice = input(f"{LB}----- \n Swap \n Act \n----- \n")
        Choice = Choice.strip(" ")
        Choice = Choice.lower()
        #Trainer["Apex"]["Stats"]["HP"] = 0
        if Choice == "swap":
            print(f"{LB}\033[34mOptions:\033[0m")
            for i in Trainer.keys():
                if Trainer[i]["Stats"]["HP"] <= 0:
                    print(f"\033[31m{i}\033[0m")
                elif i != Curr_Pokemon:
                    print(f"\033[32m{i}\033[0m")
                else:
                    print(f"\033[30m{i}\033[0m")
            Choice = input()
            Choice = Choice.strip(" ")
            try:
                if Trainer[Choice]["Stats"]["HP"] <= 0:
                    print("Pokemon HP = 0")
                elif Choice == Curr_Pokemon:
                    print("Pokemon is already chosen")
                else:
                    return ["Swap",Choice]
            except:
                print("Pokemon doesn't exist")
        if Choice == "act":
            print(f"{LB}\033[34mOptions:\033[0m")
            for i in Trainer[Curr_Pokemon]["Moves"].keys():
                print(f"\033[32m{i}\033[0m")
            Choice = input()
            Choice = Choice.strip(" ")
            try:
                if Trainer[Curr_Pokemon]["Moves"][Choice]:
                    return ["Action",Choice]
            except:
                print("Move doesn't exist")

