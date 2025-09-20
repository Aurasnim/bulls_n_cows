from libraries import mastermind_engine as me

while True:
    if me.game.navigation_pos == "menu":
        me.game.work_with_menu()
    elif me.game.navigation_pos == "game":
        me.game.work_with_game()
    elif me.game.navigation_pos == "leaderboard":
        me.game.work_with_leaderboard()
    elif me.game.navigation_pos == "description":
        me.game.work_with_description()