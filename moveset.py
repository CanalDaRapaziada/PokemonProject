Moveset = {
    "Claws":{"Attack":[["Physical",10,"Dragon","Enemy"]],"Move_Type":"Dragon"},
    "Guard":{"Stat":[["DEF","++","Self"]],"Move_Type":"Fight"},
    "Fernando de Noronha": {"Effect":[["Poison","Self"]],"Move_Type":"Bug"},
    "Oslo":{"Effect":[["Cursed","Self"]],"Move_Type":"Bug"}
}
'''
Estrutura de cada tipo de movimento
    Ataque
        "Move_Name":{"Attack":[["Name",10*int,"Type","Target"],["Name",10*int,"Type","Target"]],"Move_Type":"Type"}
    Stat
        "Move_Name":{"Stat":[["Stat1","+-","Target"],["Stat2","+-","Target"]],"Move_Type":Type"}
    Efeito
        "Move_Name":{"Effect":[["Effect1","Target"],["Effect2","Target"]],"Move_Type":Type"}
    *Pode fazer mais de uma coisa ao mesmo tempo
'''

'''
Efeitos:
Neblina
    Seta efeito como nulo
Inversão
    Troca DEF especial com física e vice versa
Amaldiçoado
    Se você atacar retira 20% da sua vida
Veneno
    Todo turno tira 1/8 da vida
Confusão
    1/6 de chance de trocar target
Encorajado
    Força o pokemon a usar o mesmo movimento nos proximos 3 turnos
Provocação
    Força o pokemon a atacar durante 3 turnos
Paralisia
    diminui a SPD pela metade
Sono
    entre 1 a 3 turnos não pode usar nenhum movimento
'''