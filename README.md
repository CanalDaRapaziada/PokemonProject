# PokemonProject

## O que é
Esse projeto busca ser apenas uma recriação do sistema de batalha pokemon, de forma extremamente simplificada, para o aprendizado de como programar em python.

Todos os direitos reservados a Pokemon Company pelo nome pokemon.

A seguir, uma breve explicação de como o sistema funciona.
Concidere que este codigo esta sujeito a mudanças, e esse arquivo deve demorar mais pra atulaizar do que o proprio codigo

## Forma dos pokemons

A função de batalha recebe como entrada Dois treinadores, que batalharam entre si.
Um treinador é definido pela seguinte lista:
    Trainer = [
    ["Poemon_name1",["Move1","Move2","Move3","Move4"]],
    ["Poemon_name2",["Move1","Move2"]], ...
    ]
Note que a lista representa apenas nomes, que sao reencontrados depois em outros dicionarios, estes nomes devem ser de criaturas ou movimentos reais, ou o trainador se torna invalido.
Não há nada que limite o tamanho de um treinador, mas o recomendando são 6 pokemons e 4 movimentos, como nos jogos originais.

    {'Name1': 
        {'Stats': {'HP': int, 'SPD': int, 'ATK': int, 'DEF': int,
                    'ATK_S": int, 'DEF_S': int, 'CRT': float, 'TYPE': str},
        'Moves': 
            {'MoveName1': {'Attack': [[Nature, Power, Type, Target]], 'Move_Type'}, 
            'MoveName2': {'Stat': [['str', '+-', 'Target']], 'Move_Type': 'str'},
            'Move_Name3':{'Effect':[["Effect1","Target"],["Effect2","Target"]],'Move_Type':"Type"}},
        'Effect': None}
    'Name2': ... }

