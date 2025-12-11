from colorama import Fore

door1 = 'O'
door2 = 'o'

color_map = {
    'v' : Fore.CYAN,
    door1 : Fore.LIGHTYELLOW_EX,
    door2 : Fore.LIGHTYELLOW_EX,
    '#' : Fore.WHITE,
    'Y' : Fore.GREEN,
    'h' : Fore.LIGHTBLACK_EX,
    'T' : Fore.LIGHTBLACK_EX,
    ' ' : Fore.WHITE   
}

move_map = {
    'w': (0,-1), # up
    'a': (-1,0), # left
    's': (0,1), # down 
    'd': (1,0), # right
    'fa': (-4,0), # teleport left
    'fd': (4,0) # teleport right
}

maps = { 
    'cave': {
        'file': 'maps/cave.txt',
        door1: 'forrest',
        door2: 'death',
        'd1_exit': (10,2), 
        'd2_exit': (0,0)
    },
    'forrest': {
        'file': 'maps/forrest.txt',
        door1: 'glade',
        door2: 'cave',
        'd1_exit': (10,1), 
        'd2_exit': (16,3)
    },
    'glade': {
        'file': 'maps/glade.txt',
        door1: 'cabin',
        door2: 'forrest',
        'd1_exit': (0,0), 
        'd2_exit': (10,10)
    },
    'cabin': {
        'file': 'maps/cabin.txt',
        door1: 'basement',
        door2: 'glade',
        'd1_exit': (0,0), 
        'd2_exit': (10,10)
    }
}

obstacles = ['#', 'Y', door1, door2 , 'h', 'T']

interactables = {
    'h': 'It\'s a chair.',
    'T': 'It\'s a table.'
}