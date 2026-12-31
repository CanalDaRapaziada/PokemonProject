# PokemonProject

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
Os dicionarios que denominam os pokemons, para depois serem chamados na criação do treinador são as seguintes:

### Creatures:

    Creatures = {
    'Poemon_name1': {'HP': int, 'SPD': int, 'ATK': int, 'DEF': int,
             'ATK_S": int, 'DEF_S': int, 'CRT': float, 'TYPE': str},
    'Poemon_name2: ... }
Os stats de cada pokemons tem uma limitação para balanceamento:
- A some de ATK, DEF, ATK_S e DEF_S deve ser  no maximo 800, onde cada um individualmente tem entre 50 a 300,
- SPD é um numero entre 10 e 100,
- CRT é uma fração sendo o numero pardrão 1/16,
- HP é um numero entre 250-550.

### Moves:

Os movimentos tem uma extrutura mais flexivels, tendo 3 tipos de ações possiveis, e qualquer conjunto sendo valido 

    Moveset = {
            "Move_Name1":{"Attack":[["Name",10*int,"Type","Target", int],["Name",10*int,"Type","Target"]],"Move_Type":"Type"}
            "Move_Name2":{"Stat":[["Stat1","+/-","Target",int],["Stat2","+/-","Target",int]],"Move_Type":Type"}
            "Move_Name3":{"Effect":[["Effect1","Target",int],["Effect2","Target",int]],"Move_Type":Type"}
    }

Ataque:

Passa na formula de ataque com o seu Power (multiplo de 10) e da o dano resultante em target (Enemy ou Self). A formula de dano é a seguinte:

$$
\text{Damage} =
\frac{21 \cdot \text{Power} \cdot \text{ATK}}
{25 \cdot \text{DEF}}
\cdot Crit \cdot Advantage \cdot STAB \cdot RandomMultiplier
$$

Crit é igual a x2 caso a chance aleatoria aconteça, representada por CRT no stats.

STAB é um multiplicador no caso do movimento ser do mesmo tipo do pokemon que esta usando

RandomMultiplier é um multiplicador aleatorio entre 0.85 e 1

Advantage representa se um ataque é efetivo, superefetivo, ou nada efetivo.
Aqui é a representação de quem é forte contra quem

```mermaid
flowchart TD
    Dragon --> Psychic

    Psychic --> Fight
    Fly --> Bug
    Fight --> Steel

    Steel --> Fly
    Bug --> Dragon

```

Stats:
Stats é uma função que permine o aumento de diminuição de um stat especifico, ate um limite de x4 ou /4, de um Target (Enemy ou self). Existem 2 formulas, uma para quando o valor esta abaixo do origina;, e outra pra quando esta a cima:

Let \(C=\text{CurNum}\), \(O=\text{OgNum}\)

$$
C_{\text{new}}=
\begin{cases}
\frac{2OC}{2O-C} & {\text{Increasse,}}\ C<O\\[8pt]
\min\left(C+\frac{O}{2},4O\right) & {\text{Increasse,}}\ C\geq O\\[8pt]
C-\frac{O}{2} & {\text{Decresse,}}\ C>O\\[8pt]
\max\left(\frac{2OC}{2O+C},\frac{O}{4}\right) & {\text{Decreasse,}}\ C\leq O\\[8pt]
\end{cases}
$$

Effect:
Effect aplica um efeito ao Target (Enemy ou Self). Segue a lista de efeitos:
- Neblina: Seta efeito como nulo
- Inversão: Troca DEF especial com física e vice versa
- Amaldiçoado Se você atacar retira 20% da sua vida
- Veneno: Todo turno tira 1/8 da vida
- Confusão: 1/6 de chance de trocar target
- Encorajado: Força o pokemon a usar o mesmo movimento nos proximos 3 turnos
- Provocação: Força o pokemon a atacar durante 3 turnos
- Paralisia: diminui a SPD pela metade
- Sono: entre 1 a 3 turnos não pode usar nenhum movimento

### Trainer
 Trainer é o dicionario real usado em battle, criado a partir da lista do treinador
       
    {'Name1': 
        {'Stats': {'HP': int, 'SPD': int, 'ATK': int, 'DEF': int,
                    'ATK_S": int, 'DEF_S': int, 'CRT': float, 'TYPE': str},
        'Moves': 
            {'MoveName1': {'Attack': [[Nature, Power, Type, Target]], 'Move_Type'}, 
            'MoveName2': {'Stat': [['str', '+-', 'Target']], 'Move_Type': 'str'},
            'Move_Name3':{'Effect':[["Effect1","Target"],["Effect2","Target"]],'Move_Type':"Type"}},
        'Effect': None}
    'Name2': ... }

