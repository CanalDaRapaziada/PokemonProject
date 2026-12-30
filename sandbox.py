import random
from creatures import ADV
from time import sleep
'''
    ATK
    POWER
    DEF
    CRIT
    ADV
    STAB
'''


'''
    ((21 * poder * (ataque/defesa))/25)*2 (se tiver CRT) 
    * 1.5(caso tenha vantagem) * 1.5 (caso seja do mesmo tipo) * rand(217-225)/225
'''


'''
    Dragon > Psychic
    Psychic > Fight
    Fight > Steel
    Steel > Fly
    Fly > Bug
    Bug > Dragon
'''


def damage(ATK, POWER, DEF, CRIT, ATK_Type, DEF_Type, Type):
    Damage_Value = (21 * POWER * (ATK/(DEF*1)))/25
    Damage_Value = Damage_Value*2 if random.randint(1,int(1/CRIT)) == 1 else Damage_Value
    Damage_Value = Damage_Value*1.5 if ADV.index(ATK_Type) == ADV.index(DEF_Type)-1 else Damage_Value
    Damage_Value = Damage_Value*0.75 if ADV.index(ATK_Type) == ADV.index(DEF_Type)+1 else Damage_Value
    Damage_Value = Damage_Value*1.5 if ATK_Type == Type else Damage_Value
    Damage_Value = Damage_Value*(random.randint(217,225))/225
    return round(Damage_Value)

#while True: 
    #print(damage(250,120,200,1/16,"Fight","Fight","Fight"))
    #sleep(0.5)

