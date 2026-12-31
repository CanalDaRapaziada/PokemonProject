from random import randint
from creatures import ADV
from creatures import Creatures


def move_analize(Attacker,Defender,Attacker_Dic,Defender_Dic,Move_Name):

    Move = Attacker_Dic[Attacker]["Moves"][Move_Name]

    if "Attack" in Move.keys():
        for i in Move["Attack"]:
            if i[4] < randint(1,100):
                continue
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
        if Attacker_Dic[Attacker]["Effect"] == "Cursed":
            Attacker_Dic[Attacker]["Stats"]["HP"] += -Creatures[Attacker]["HP"]/5
            print(Attacker + " was damaged by the damned souls by " + str(round(Creatures[Attacker]["HP"]/5)) + " because it was cursed.")

    if "Stat" in Move.keys():
        for i in Move["Stat"]:
            if i[3] < randint(1,100):
                continue
            Target = i[2]
            Confusion_Output = "."
            Stat_Operation = " increased " if i[1][0] == "+" else " decreased "
            Is_Sharply = "" if len(i[1]) < 2 else " sharply"
            if Attacker_Dic[Attacker]["Effect"] == "Confusion" and randint(1,6) == 1:
                Target = "Enemy" if Target == "Self" else "Self"
                Confusion_Output = " in it's confusion."
            if Target == "Self":
                Stat_Change = stats_change(Attacker,Attacker_Dic,i)
                if Attacker_Dic[Attacker]["Stats"][i[0]] == Stat_Change:
                    Stat_Operation = Stat_Operation[:-2] + " "
                    print (Attacker + " tried to" + Stat_Operation + "its " + i[0] + Confusion_Output + " But it failed.")
                else:
                    Attacker_Dic[Attacker]["Stats"][i[0]] = Stat_Change
                    print (Attacker + Is_Sharply + Stat_Operation + "its " + i[0] + Confusion_Output)
            elif Target == "Enemy":
                Stat_Change = stats_change(Defender,Defender_Dic,i)
                if Defender_Dic[Defender]["Stats"][i[0]] == Stat_Change:
                    Stat_Operation = Stat_Operation[:-2] + " "
                    print (Attacker + " tried to" + Stat_Operation + Defender + "'s "+ i[0] + Confusion_Output + " But it failed.")
                else:
                    Defender_Dic[Defender]["Stats"][i[0]] = Stat_Change
                    print (Attacker + Is_Sharply + Stat_Operation + Defender + "'s " + i[0] + Confusion_Output)

    if "Effect" in Move.keys():
        for i in Move["Effect"]:
            if i[2] < randint(1,100):
                continue
            Target = i[1]
            Confusion_Output = "."
            if Attacker_Dic[Attacker]["Effect"] == "Confusion" and randint(1,6) == 1:
                Target = "Enemy" if Target == "Self" else "Self"
                Confusion_Output = " in it's confusion."
            if Target == "Self":
                Effect_Changed = effect_apply(Attacker,Attacker_Dic,i)
                if Effect_Changed:
                    print (Attacker + " applied " + i[0] + " to itself.")
                else:
                    print (Attacker + " tried to apply " + i[0] + " to itself" + Confusion_Output + " But it failed.")
            elif Target == "Enemy":
                Effect_Changed = effect_apply(Defender,Defender_Dic,i)
                if Effect_Changed:
                    print (Attacker + " applied " + i[0] + " to " + Defender + Confusion_Output)
                else:
                    print (Attacker + " tried to apply " + i[0] + " to " + Defender + Confusion_Output + " But it failed.")      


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
    
    if Name not in Creatures:
        return 0

    for i in range(len(Move_List[1])):
        Process += 1 if Move_List[1][i] == "+" else - 1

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


def effect_apply(Name,Trainer,Move_List):
    
    '''
    Faz alguma coisa
    '''

    New_Effect = Move_List[0]
    if New_Effect == "Haze":
        New_Effect = None
    if Name in Creatures:
        if (Trainer[Name]["Effect"] == None) ^ (New_Effect == None):
            Trainer[Name]["Effect"] = New_Effect
            return True
        else:
            return False

