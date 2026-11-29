import tiles
def read_player_move(hand):
    to_exit = False
    while not to_exit:
        choice = input("""
        to drow enter d: 
        to play move enter p:
        """)
        if choice.strip().lower == "d":
            return None
        elif choice.strip().lower == "p":
            if len(hand) < 3:
                print("your hand is empti get new tiles")
                to_exit = True
                return None
            else:
                t_list = []
                ok = False
                while True:
                    t_list = set(int(input("enter the indecses (min 3): ")))
                    if len(t_list) >=3:
                        n_legal = [t for t in t_list if t >=0 and t < len(hand)]
                        if n_legal == False:
                            n_legal = tiles.is_valid_set(t_list)
                            if n_legal == True:
                                return t_list
                            else:
                                print("indexses not legal")
                        else:
                            print("indexses not exist")    
                    else:
                        print("minimu 3 tiles")
        



def find_computer_move(hand):
    for h in hand: 
        number = h[0]
        legal = []
        for i in range(0,len(hand)):
            if hand[i][0] == number:
                legal.append(i)
        if len(legal) >= 3:
            return legal
        else:
            hand = sorted(hand)
            color = h[1]
            number = h[0]
            legal = []
            for i in range(0,len(hand)):
                if hand[i][1] == color and hand[i][0]== number:
                    number += 1
                    legal.append(hand[i])
            if len(legal) >= 3:
                return legal
    return False



def play_turn(hand, pool, table, move):
    if move == False:
        if pool != False:
            hand.append(pool.pop(0))
            print("teil add")
        else:
            return "end"
    else:
        tiles.play_set(hand,table,move)









            


