import os
from colorama import Fore, init
init()  # Initialize colorama
from data import maps, move_map, color_map, obstacles, interactables, door1, door2

####################################################
# Functions                          
####################################################

# ------------------------------
# Screen Managementd
# ------------------------------

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def draw_screen():
    clear_screen()
    for row in game_state['map_data']: # For each row in the 2D list map_data
        row_str = "".join(color_map.get(char, Fore.WHITE) + char  for char in row)  
        print(row_str)

# ------------------------------
# Map Handeling
# ------------------------------

def check_door(game_state, exit_door):
    if game_state['current_map'] == 'cave' and exit_door == 'd1_exit':
        save_map(game_state)
        with open(game_state['maps']['forrest']['file'], 'r') as file:
            game_state['map_data'] = [list(line.strip()) for line in file]
            game_state['current_map'] = 'forrest'
            old_map = 'cave'
            load_map(game_state, old_map, exit_door)
    elif game_state['current_map'] == 'forrest' and exit_door == 'd2_exit':
        save_map(game_state)
        with open(game_state['maps']['cave']['file'], 'r') as file:
            game_state['map_data'] = [list(line.strip()) for line in file]
            game_state['current_map'] = 'cave'
            old_map = 'forrest'
            load_map(game_state, old_map, exit_door)
    elif game_state['current_map'] == 'forrest' and exit_door == 'd1_exit':
        save_map(game_state)
        with open(game_state['maps']['glade']['file'], 'r') as file:
            game_state['map_data'] = [list(line.strip()) for line in file]
            game_state['current_map'] = 'glade'
            old_map = 'forrest'
            load_map(game_state, old_map, exit_door)
    elif game_state['current_map'] == 'glade' and exit_door == 'd2_exit':
        save_map(game_state)
        with open(game_state['maps']['forrest']['file'], 'r') as file:
            game_state['map_data'] = [list(line.strip()) for line in file]
            game_state['current_map'] = 'forrest'
            old_map = 'glade'
            load_map(game_state, old_map, exit_door)
            
def save_map(game_state):
    x, y = game_state['player_stats']['player_pos']
    game_state['map_data'][y][x] = ' '
    current_map = game_state['current_map']
    file_path = game_state['maps'][current_map]['file']
    
    with open(file_path, 'w') as file:
        for row in game_state['map_data']:
            file.write(''.join(row) + '\n')

def load_map(game_state,old_map, exit_door):
    new_pos =  game_state['maps'][old_map][exit_door]
    # Update players position
    game_state['player_stats']['player_pos'] = new_pos
    x,y = new_pos
    game_state['map_data'][y][x] = 'v'
    draw_screen()
    print(f'You left the {old_map}.')
    print(game_state['current_map'])
    
# ------------------------------
# Player Handeling
# ------------------------------

def find_player(map_data):
    for y, row in enumerate(map_data):
        for x, char in enumerate(row):
            if char == 'v':
                return x,y
            
def player_movement(game_state, move_map, action, obstacles):
    player_x, player_y = game_state['player_stats']['player_pos']
    map_data = game_state['map_data']
    dx, dy = move_map[action] # Change in x,y
    new_x = player_x + dx
    new_y = player_y + dy
    if map_data[new_y][new_x] not in obstacles:
        map_data[player_y][player_x] = ' '
        map_data[new_y][new_x] = 'v'
        player_x, player_y = new_x, new_y
        game_state['player_stats']['player_pos'] = (player_x, player_y)
        draw_screen()
    else:
        print('Blocked')

def check_adj_tiles(game_state):
    x, y = game_state['player_stats']['player_pos']
    map_data = game_state['map_data']
    return {
        'above': map_data[y-1][x],
        'below': map_data[y+1][x],
        'left of': map_data[y][x-1],
        'right of': map_data[y][x+1]
    }

def player_interact(game_state):
    adjacent_tiles = check_adj_tiles(game_state)
    found = False
    for direction, tile in adjacent_tiles.items():
        if tile == door1:
            check_door(game_state, 'd1_exit')
            found = True
        if tile == door2:
            check_door(game_state, 'd2_exit')
            found = True
        if tile in interactables:
            print(interactables[tile])
            found = True

    if not found:
        print('Not much here...')      

def player_help():
    print('Use the [WASD] keys to move.')
    print('Use the [FA] or [FD] to teleport!')
    print('Use the [E] key to interact.')
    print('Use the [P] key to see position.')

####################################################
# Game On Start                    
####################################################

current_map = 'cave'
with open(maps[current_map]['file'], 'r') as file:
        map_data = [list(line.strip()) for line in file]

player_x, player_y = find_player(map_data)
player_stats = {'player_pos' : (player_x, player_y)}

game_state = {
    'map_data': map_data,
    'maps': maps,
    'current_map': current_map,
    'player_stats': player_stats
}

# Initial Screen
clear_screen()
draw_screen()

####################################################
# Game Loop                  
####################################################

while True:
    action = input('Action: ').lower() 

    # If input is a direction input
    if action in move_map: 
        player_movement(game_state, move_map, action, obstacles)
    elif action == 'e':
        player_interact(game_state)
    elif action == 'p':
        print(game_state['player_stats']['player_pos'])
    elif action == 'help':
        player_help()
    else:
        print('Unknown Action')
