import rps_helpers as rps
import time
 #---------------------------------------------------------------------
  #---------------------------------------------------------------------
   #---------------------------------------------------------------------
    #---------------------------------------------------------------------

def run() -> None:
    while True:
        wins = 0
        losses = 0
        draws = 0

        rps.show_start_screen()
        while True:
            key = rps.normalize_key(rps.getwch())
            if not key:
                continue
            if key == "q":
                rps.clear_screen()
                return
            break
 #---------------------------------------------------------------------
        rps.clear_screen()
        rps.print_header()
        rps.print_instructions()
        rps.print_scoreboard(wins, losses, draws)

        while True:
            key = rps.normalize_key(rps.getwch())
            if not key:
                continue

            if key == "q":
                rps.clear_screen()
                return
 #---------------------------------------------------------------------
            if key == "n":
               
                break

            player_choice = rps.key_to_choice(key)
            if player_choice is None:
                rps.print_invalid_key_message()
                continue

            rps.show_loading_screen(player_choice)

            computer_choice = rps.random_choice()
            result = rps.outcome(player_choice, computer_choice)

            if result == "win":
                wins += 1
            elif result == "lose":
                losses += 1
            else:
                draws += 1

            
            rps.clear_screen()
            rps.print_header()
            rps.print_round_result(player_choice, computer_choice, result)

            time.sleep(3)

            rps.clear_screen()
            rps.print_header()
            rps.print_instructions()
            rps.print_scoreboard(wins, losses, draws)
            
            
            
            
            
            
     #---------------------------------------------------------------------


if __name__ == "__main__":
    try:
        run()
    except KeyboardInterrupt:
       
        rps.clear_screen()

