from random import randint
from creatures import ADV


def move_analize(Attacker,Defender,Attacker_Dic,Defender_Dic,Move_Name):

    Move = Attacker_Dic[Attacker]["Moves"][Move_Name]

    if "Attack" in Move.keys():
        for i in Move["Attack"]:
            Target = i[3]
            Confusion_Output = "."
            if Attacker_Dic[Attacker]["Effect"] == "Confusion" and randint(1,6) == 1:
                Target = "Enemy" if Target == "Self" else "Self"
                Confusion_Output = " in it's confusion."
            if Target == "Self":
                Damage = damage(Attacker,Attacker,Attacker_Dic,Attacker_Dic,i)
                Attacker_Dic[Attacker]["Stats"]["HP"] += -Damage
                print (Attacker + " delt " + str(Damage) + " to " + "self" + Confusion_Output)
            elif Target == "Enemy":
                Damage = damage(Attacker,Defender,Attacker_Dic,Defender_Dic,i)
                Defender_Dic[Defender]["Stats"]["HP"] += -Damage
                print (Attacker + " delt " + str(Damage) + " to " + Defender + Confusion_Output)

    if "Stat" in Move.keys():
        for i in Move["Stat"]:
            Target = i[2]
            Confusion_Output = "."
            if Attacker_Dic[Attacker]["Effect"] == "Confusion" and randint(1,6) == 1:
                Target = "Enemy" if Target == "Self" else "Self"
                Confusion_Output = " in it's confusion."
            if Target == "Self":
                Stat_Change = stats_change(Attacker,Attacker_Dic,Attacker_Dic,i)
                Attacker_Dic[Attacker]["Stats"]["HP"] += -Damage
                print (Attacker + " delt " + str(Damage) + " to " + "self" + Confusion_Output)
            elif Target == "Enemy":
                Damage = damage(Attacker,Defender,Attacker_Dic,Defender_Dic,i)
                Defender_Dic[Defender]["Stats"]["HP"] += -Damage
                print (Attacker + " delt " + str(Damage) + " to " + Defender + Confusion_Output)



def damage(Attacker,Defender,Attacker_Dic,Defender_Dic,Move_List):

    '''
    Calcula o dano que o pokemon atacante desfirá contra o pokemon defensor
    '''

    Attacker_Stats = Attacker_Dic[Attacker]["Stats"]
    Defender_Stats = Defender_Dic[Defender]["Stats"]

    Is_Physical = True if Move_List[0] == "Physical" else False
    ATK = Attacker_Stats["ATK"] if Is_Physical else Attacker_Stats["ATK_S"]
    DEF = Defender_Stats["DEF"] if Is_Physical else Defender_Stats["DEF_S"]
    CRT = Attacker_Stats["CRT"]
    Attacker_Type = Attacker_Stats["TYPE"]
    Defender_Type = Defender_Stats["TYPE"]
    Power = Move_List[1]
    ATK_Type = Move_List[2]
    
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


def effect_apply(Name,Trainer,Move_List):
    
    '''
    Faz alguma coisa
    '''

    New_Effect = Move_List[0]
    if Name in Creatures:
        if Trainer[Name]["Effect"] == None:
            Trainer[Name]["Effect"] = New_Effect
        else:
            return

