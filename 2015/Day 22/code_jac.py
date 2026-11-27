import heapq

spell_keys = ['cost', 'damage', 'heal', 'armour', 'mana', 'timer']

# cost, damage, heal, armour, mana, turns
SPELLS = {'missile': {k: v for k, v in zip(spell_keys, [53, 4, 0, 0, 0, 0])},
          'drain': {k: v for k, v in zip(spell_keys, [73, 2, 2, 0, 0, 0])},
          'shield': {k: v for k, v in zip(spell_keys, [113, 0, 0, 7, 0, 6])},
          'poison': {k: v for k, v in zip(spell_keys, [173, 3, 0, 0, 0, 6])},
          'recharge': {k: v for k, v in zip(spell_keys, [229, 0, 0, 0, 101, 5])}
          }

BOSS = {'hp': 55, 'damage': 8}
WIZARD = {'hp': 50, 'mana': 500, 'armour': 0, 'missile': 0, 'drain': 0, 'shield': 0, 'poison': 0, 'recharge': 0}

def get_next_spells():
    return [spell for spell in SPELLS.keys() if WIZARD[spell] == 0 and WIZARD['mana'] >= SPELLS[spell]['cost']]

def apply_spell_effects():
    for spell in SPELLS.keys():
        if WIZARD[spell] > 0:
            # do spell
            BOSS['hp'] -= SPELLS[spell]['damage']
            WIZARD['hp'] += SPELLS[spell]['heal']
            WIZARD['armour'] = SPELLS[spell]['armour']
            WIZARD['mana'] += SPELLS[spell]['mana']
            # reduce timer
            WIZARD[spell] -= 1
            
def cast_spell(spell):
    WIZARD['mana'] -= SPELLS[spell]['cost']
    if spell == 'missile':
        BOSS['hp'] -= SPELLS[spell]['damage']
    elif spell == 'drain':
        BOSS['hp'] -= SPELLS[spell]['damage']
        WIZARD['hp'] += SPELLS[spell]['heal']
    else:
        WIZARD[spell] = SPELLS[spell]['timer']
            
def take_wizard_turn(spell):
    apply_spell_effects()
    cast_spell(spell)

def take_boss_turn():
    apply_spell_effects()
    max(WIZARD['hp'] - BOSS['damage'] + WIZARD['armour'], 1)

def dijkstra(graph, start):
    # node -> (cost, )
    costs = {node: float("inf") for node in graph}
    costs[start] = 0

    queue = [(0, start)]

    while queue:
        current_distance, current_node = heapq.heappop(queue)

        # Ignore outdated entries
        if current_distance > costs[current_node]:
            continue

        for neighbour, weight in graph[current_node]:
            new_distance = current_distance + weight

            if new_distance < costs[neighbour]:
                costs[neighbour] = new_distance
                heapq.heappush(queue, (new_distance, neighbour))

    return costs

print(dijkstra())

def get_mana_total(player='wizard', spending=0):
    if WIZARD['mana'] <= 0 or WIZARD['hp'] <= 0:
        return [999_999]

    if BOSS['hp'] <= 0:
        return [spending]

    results = []

    if player == 'wizard':
        for spell in get_next_spells():
            take_wizard_turn(spell)
            results.extend(get_mana_total(player='boss',spending=spending + SPELLS[spell]['cost']))
    else:
        take_boss_turn()
        results.extend(get_mana_total(player='wizard', spending=spending))

    return results
    
# get_mana_total()
