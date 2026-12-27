from moveset import Moveset 
ADV = [
    "Dragon",
    "Psychic",
    "Fight",
    "Steel",
    "Fly",
    "Bug",
    "Dragon"
    ]


Creatures = {
    "Apex":{"HP":100,"SPD":15,"ATK":1500000,"DEF":10,"CRT":1/16,"TYPE":"Dragon"},
    "Scorn":{"Psychic"},
    #Fight
    "Bosom":{"HP":320,"SPD":35,"ATK":250,"DEF":200,"ATK_S":50,"DEF_S":100,"CRT":1/16,"TYPE":"Fight"},
    #Steel
    "Shieldar":{"HP":1,"SPD":20,"ATK":75,"DEF":300,"ATK_S":75,"DEF_S":150,"CRT":1/16,"TYPE":"Steel"},
    "Zenith":{"HP":120,"SPD":10,"ATK":67,"DEF":80,"CRT":1/16,"TYPE":"Steel"},
    #Bug
    "Buggy-o-Tron":{"HP":300,"SPD":60,"ATK":150,"DEF":150,"ATK_S":150,"DEF_S":150,"CRT":1/16,"TYPE":"Bug"}
}

'''
    Dragon > Psychic
    Psychic > Fight
    Fight > Steel
    Steel > Fly
    Fly > Bug
    Bug > Dragon
    Dragon = Swipper
    Psychic = dano bruto especial
    Fight = dano bruto fisico
    Steel = atrasar
    Fly = Buff
    Bug = status effect/ataque de prioridade
'''

'''
*A soma de todos os Stats de combate é 600
Range dos status:
    SPD: 20-100
    HP: 250-550
    Outros: 50-300

'''

def creature_creator(Trainer):

    '''
    cria um dicionário com status e movimentos numa tabela base
    {'Name1': 
        {'Stats': {'HP': int, 'SPD': int, 'ATK': int, 'DEF': int,
                   'ATK_S": int, 'DEF_S': int, 'CRT': float, 'TYPE': str},
        'Moves': 
            {'MoveName1': {'Attack': [[Nature, Power, Type, Target]], 'Move_Type'}, 
            'MoveName2': {'Stat': [['str', '+-', 'Target']], 'Move_Type': 'str'},
            'Move_Name3':{'Effect':[["Effect1","Target"],["Effect2","Target"]],'Move_Type':"Type"}},
        'Effect': None}
    'Name2': ... }
    '''

    Creature_Dictionary = {}
    for i in Trainer:
        #kslaslaks
        if Creatures[i[0]]:
            Creature_Moves = {}
            Fé = i[1]
            for j in Fé:
                if Moveset[j]:
                    Creature_Moves[j] = Moveset[j]
            Creature_Dictionary[i[0]] = {"Stats":Creatures[i[0]],"Moves":Creature_Moves,"Effect":None}
    return Creature_Dictionary

