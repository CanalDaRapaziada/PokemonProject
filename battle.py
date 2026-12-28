#from moveset import Moveset 
from creatures import Creatures 
from creatures import ADV
from creatures import creature_creator 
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
    
    #Define o modo de input
    if IA[0]:
        Operation1 = ia_input(Trainer1,Curr_Pokemon1)
    else:
        Operation1 = player_input(Trainer1,Curr_Pokemon1)
    if IA[1]:
        Operation2 = ia_input(Trainer2,Curr_Pokemon2)
    else:
        Operation2 = player_input(Trainer2,Curr_Pokemon2)

    #Gerencia prioridade de troca e ordem de ação
    if Operation1[0] == "Swap":
        Curr_Pokemon1 = Operation1[1]
    if Operation2[0] == "Swap":
        Curr_Pokemon2 = Operation2[1]
    if Operation1[0] == "Action" and Operation2[0] == "Action":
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


def damage(Attacker,Defender,Attacker_Dic,Defender_Dic,Move):

    '''
    Calcula o dano que o pokemon atacante desfirá contra o pokemon defensor
    '''

    Attacker_Stats = Attacker_Dic[Attacker]["Stats"]
    Defender_Stats = Defender_Dic[Defender]["Stats"]

    Is_Physical = True if Move[0] == "Physical" else False
    ATK = Attacker_Stats["ATK"] if Is_Physical else Attacker_Stats["ATK_S"]
    DEF = Defender_Stats["DEF"] if Is_Physical else Defender_Stats["DEF_S"]
    CRT = Attacker_Stats["CRT"]
    Attacker_Type = Attacker_Stats["TYPE"]
    Defender_Type = Defender_Stats["TYPE"]
    Power = Move[1]
    ATK_Type = Move[2]
    
    Damage_Value = (21 * Power * (ATK/(DEF*1)))/25
    Damage_Value = Damage_Value*2 if randint(1,int(1/CRT)) == 1 else Damage_Value
    Damage_Value = Damage_Value*1.5 if ADV.index(ATK_Type) == ADV.index(Defender_Type)-1 else Damage_Value
    Damage_Value = Damage_Value*0.75 if ADV.index(ATK_Type) == ADV.index(Defender_Type)+1 else Damage_Value
    Damage_Value = Damage_Value*1.5 if ATK_Type == Attacker_Type else Damage_Value
    Damage_Value = Damage_Value*(randint(217,225))/225
    return round(Damage_Value)


def stats_change(Name,Trainer,Move_List):

    '''
    Usa a fórmula correta para modificar o valor de um status 
    de um pokemon baseado no valor original
    '''

    Stat = Move_List[0]
    Process = 0
    for i in range(len(Move_List[1])):
        Process += 1 if Move_List[1][i] == "+" else - 1
    if Name in Creatures:
        CurNum = Trainer[Name]["Stats"][Stat]
        OgNum = Creatures[Name][Stat]
        while Process != 0:
            if Stat == "CRT":
                if Process > 0:
                    CurNum = min(CurNum*2,1/2)
                    Process += -1
                elif Process < 0:
                    CurNum = max(CurNum/2,1/16)
                    Process += 1
            if Process > 0:
                if CurNum < OgNum:
                    CurNum = 2 * OgNum * CurNum / (2 * OgNum - CurNum)
                else:
                    CurNum = min(CurNum + OgNum / 2, OgNum*4)
                Process += -1

            elif Process < 0:
                if CurNum > OgNum:
                    CurNum = CurNum - OgNum / 2
                else:
                    CurNum = max(2 * OgNum * CurNum / (2 * OgNum + CurNum), OgNum/4)
                Process += 1
        return round(CurNum)
    else:
        return 0

def effect_apply()