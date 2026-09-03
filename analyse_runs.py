import json
from pathlib import Path


def print_a10_solo_win_rate(directory):
    a10_solo_runs = []

    for file_path in directory.iterdir():
        data = json.loads(file_path.read_text(encoding='utf-8'))
        if data['ascension'] == 10 and len(data['players']) == 1:
            a10_solo_runs.append(data)

    wins = 0
    losses = 0
    for run in a10_solo_runs:
        if run['win'] == True:
            wins += 1
        elif run ['win'] == False:
            losses += 1

    winrate = round(100 * wins / (wins + losses), 1)

    print('A10 Solo Win Stats')
    print(f'Wins: {wins}, Losses: {losses}')
    print(f'Winrate: {winrate}%')
    print()


def print_multiplayer_run_rate(directory):
    runs = []

    for file_path in directory.iterdir():
            data = json.loads(file_path.read_text(encoding='utf-8'))
            runs.append(data)

    multiplayer_runs = 0
    solo_runs = 0
    for run in runs:
        player_count = len(run['players'])
        if player_count > 1:
            multiplayer_runs += 1
        elif player_count == 1:
            solo_runs += 1

    rate = round(100 * multiplayer_runs / (multiplayer_runs + solo_runs), 1)

    print('Multiplayer Run Stats')
    print(f'Multiplayer: {multiplayer_runs}, Solo: {solo_runs}')
    print(f'Rate: {rate}%')
    print()


def print_a10_solo_act_1_death_rate(directory):
    a10_solo_losses = []

    for file_path in directory.iterdir():
            data = json.loads(file_path.read_text(encoding='utf-8'))
            if data['ascension'] == 10 and len(data['players']) == 1 and data['win'] == False:
                a10_solo_losses.append(data)

    act_1 = 0
    act_2 = 0
    act_3 = 0
    for run in a10_solo_losses:
        act = len(run['map_point_history'])
        if act == 1:
            act_1 += 1
        elif act == 2:
            act_2 += 1
        elif act == 3:
            act_3 += 1

    total = act_1 + act_2 + act_3
    act_1_rate = round(100 * act_1 / total, 1)
    act_2_rate = round(100 * act_2 / total, 1)
    act_3_rate = round(100 * act_3 / total, 1)

    print('A10 Solo Losses Act Stats')
    print(f'Act 1: {act_1}, Act 2: {act_2}, Act 3: {act_3}')
    print(f'Act 1 Rate: {act_1_rate}%, Act 2 Rate: {act_2_rate}%, Act 3 Rate: {act_3_rate}%')
    print()


def print_doll_room_pick_rate(directory, steam_id):
    runs = []
    
    for file_path in directory.iterdir():
            data = json.loads(file_path.read_text(encoding='utf-8'))
            runs.append(data)

    bing_bong = 0
    daughter_of_the_wind = 0
    mr_struggles = 0
    for run in runs:
        players = run['players']
        if len(players) == 1:
            relics = players[0]['relics']
        else:
            for player in players:
                if player['id'] == steam_id:
                    relics = player['relics']

        for relic in relics:
            relic_id = relic['id']
            if relic_id == 'RELIC.BING_BONG':
                bing_bong += 1
            elif relic_id == 'RELIC.DAUGHTER_OF_THE_WIND':
                daughter_of_the_wind += 1
            elif relic_id == 'RELIC.MR_STRUGGLES':
                mr_struggles += 1

    total = bing_bong + daughter_of_the_wind + mr_struggles
    bing_bong_rate = round(100 * bing_bong / total, 1)
    daughter_of_the_wind_rate = round(100 * daughter_of_the_wind / total, 1)
    mr_struggles_rate = round(100 * mr_struggles / total, 1)

    print('Doll Room Pick Stats')
    print(f'Bing Bong: {bing_bong}, Daughter of the Wind: {daughter_of_the_wind}, Mr Struggles: {mr_struggles}')
    print(f'Bing Bong Rate: {bing_bong_rate}%, Daughter of the Wind Rate: {daughter_of_the_wind_rate}%, Mr Struggles Rate: {mr_struggles_rate}%')
    print()


def print_clone_win_rate(directory, steam_id):
    runs = []
    
    for file_path in directory.iterdir():
            data = json.loads(file_path.read_text(encoding='utf-8'))
            runs.append(data)

    clone_runs = []    
    for run in runs:
        players = run['players']
        if len(players) == 1:
            relics = players[0]['relics']
        else:
            for player in players:
                if player['id'] == steam_id:
                    relics = player['relics']

        for relic in relics:
            if relic['id'] == 'RELIC.PAELS_GROWTH':
                clone_runs.append(run)

    wins = 0
    losses = 0
    for run in clone_runs:
        if run['win'] == True:
            wins += 1
        elif run['win'] == False:
            losses += 1

    winrate = round(100 * wins / (wins + losses), 1)
    
    print('Clone Run Stats')
    print(f'Wins: {wins}, Losses: {losses}')
    print(f'Winrate: {winrate}%')
    print()


def print_a10_solo_win_rate_by_class(directory, character):
    a10_solo_runs = []

    for file_path in directory.iterdir():
        data = json.loads(file_path.read_text(encoding='utf-8'))
        if data['ascension'] == 10 and len(data['players']) == 1:
            a10_solo_runs.append(data)

    wins = 0
    losses = 0
    for run in a10_solo_runs:
        if run['players'][0]['character'] == character:
            if run['win'] == True:
                wins += 1
            elif run ['win'] == False:
                losses += 1

    winrate = round(100 * wins / (wins + losses), 1)

    print(f'A10 Solo {character.split('.')[1].title()} Win Stats')
    print(f'Wins: {wins}, Losses: {losses}')
    print(f'Winrate: {winrate}%')
    print()


def print_a10_solo_win_rate_by_classes(directory, characters):
    a10_solo_runs = []
    
    for file_path in directory.iterdir():
        data = json.loads(file_path.read_text(encoding='utf-8'))
        if data['ascension'] == 10 and len(data['players']) == 1:
            a10_solo_runs.append(data)

    wins = 0
    losses = 0
    for run in a10_solo_runs:
        if run['players'][0]['character'] in characters:
            if run['win'] == True:
                wins += 1
            elif run ['win'] == False:
                losses += 1

    winrate = round(100 * wins / (wins + losses), 1)

    print(f'A10 Solo {', '.join([character.split('.')[1].title() for character in characters])} Win Stats')
    print(f'Wins: {wins}, Losses: {losses}')
    print(f'Winrate: {winrate}%')
    print()



players = {'bailey': {'directory': 'Bailey Run Files', 'steam_id': 76561199478884605},
           'josh': {'directory': 'Josh Run Files', 'steam_id': 76561199090321169},
           'ryan': {'directory': 'Ryan Run Files', 'steam_id': 76561199123780431}}

player = 'bailey'
directory = Path(players['bailey']['directory'])
steam_id = players['bailey']['steam_id']


print_a10_solo_win_rate(directory)
print_multiplayer_run_rate(directory)
print_a10_solo_act_1_death_rate(directory)
print_doll_room_pick_rate(directory, steam_id)
print_clone_win_rate(directory, steam_id)
print_a10_solo_win_rate_by_class(directory, 'CHARACTER.IRONCLAD')
print_a10_solo_win_rate_by_class(directory, 'CHARACTER.SILENT')
print_a10_solo_win_rate_by_class(directory, 'CHARACTER.REGENT')
print_a10_solo_win_rate_by_class(directory, 'CHARACTER.NECROBINDER')
print_a10_solo_win_rate_by_class(directory, 'CHARACTER.DEFECT')
print_a10_solo_win_rate_by_classes(directory, ['CHARACTER.IRONCLAD', 'CHARACTER.SILENT', 'CHARACTER.REGENT', 'CHARACTER.NECROBINDER'])