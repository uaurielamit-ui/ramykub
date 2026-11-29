import tiles
import turn
def print_in(cards):
    new = []
    number = 0
    for c in cards:
        new.append((c , [number]))
    return new





def play_game():
    pool = tiles.create_pool()
    tabel =[]
    p_hand = [] 
    c_hand = []
    if_pass = 0
    card = 0 
    for i in range(9):
        p_hand.append(pool.pop(i)) 
        c_hand.append(pool.pop(i)) 
    end = False
    while not end:
        print(f"""
        tabel = {print_in(tabel)}
        comuter tiles = {len(c_hand)}
        player tiles = {print_in(p_hand)}

        your tern: 

        """)
        move = turn.read_player_move(p_hand)
        if move == None:
            p_hand.append(pool.pop(0))
        else:
            e = turn.play_turn(p_hand,pool,tabel,move)
            if e == "end":
                if_pass += 1
                if if_pass == 2:
                    end = True
            print("add to table sexis")
            end = True
        move = turn.find_computer_move(c_hand)
        if move == False:
            c_hand.append(pool.pop(0))
        else:
            e = turn.play_turn(c_hand,pool,tabel,move)
            if e == "end":
                if_pass += 1
                if if_pass == 2:
                    end = True
            print(f"computer play tabel = {print_in(tabel)}")
    if len(p_hand) > len(c_hand):
        print("computer win!!!!!!!1")
    elif len(p_hand) < len(c_hand):
        print("player win!!!!!!!1")
    else:
        print("no winner this time")



def main():
    input("to start game pres enter")   
    play_game()

main()