import random
def create_pool():
    tiles = []
    types = ["R", "B", "K", "O"]
    for r in range (0,2):
        for t in types:
            for i in range(1,14):
                tiles.append((i,t)) 
    tiles = mix_tiles(tiles)
    return tiles




def mix_tiles(tiles):
    for i in range (0,1000):
        num1 = random.randint(0,103)
        num2 = random.randint(0,103)
        while num1 == num2:
            num2 = random.randint(0,103)
        tiles[num1],tiles[num2] = tiles[num2],tiles[num1]
    return tiles




def is_valid_set(tiles):
    number = tiles[0][0]
    wrong = False
    wrong = [t for t in tiles if t[0]!=number]
    if wrong == False:
        return True

    color = tiles[0][1]
    wrong = False
    wrong = [t for t in tiles if t[1]!=color]
    if wrong != False:
        return False
    else:
        tiles = sorted(tiles)
        number = tiles[0][0]
        for t in tiles:
            if t [0] == number:
                number += 1
            else:
                return False
        return True 
    
    

def play_set(hand, table, indexes):
    list1 = []
    for i in indexes:
        list1.append(hand.pop(i))
    table.append(list1)











