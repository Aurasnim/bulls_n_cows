import random
from termcolor import cprint, colored
import keyboard
from libraries.leaderboard import print_leaderboard, leaderboard_add
from libraries.printing import print_win, print_menu, print_descrption
import logging.config
from libraries.log_settings import log_config

logging.config.dictConfig(log_config)
log = logging.getLogger("bulls_n_cows")

class Game:

    def __init__(self):
        self.navigation_pos = "menu"

    def work_with_menu(self):
        print_menu()

        choice = int(input(colored(" Введите номер: ", color ="light_magenta", on_color ="on_grey", attrs = ["bold", "blink"])))
        if choice == 1:
            self.navigation_pos = "game"
            log.info(f"Переключились на {self.navigation_pos}")
            self.game_logic()
        elif choice == 2:
            self.navigation_pos = "leaderboard"
            log.info(f"Переключились на {self.navigation_pos}")
            print_leaderboard()
        elif choice == 3:
            self.navigation_pos = "description"
            log.info(f"Переключились на {self.navigation_pos}")
            print_descrption()
        else:
            exit()

    def work_with_game(self):
        if keyboard.is_pressed("shift"):
            self.navigation_pos = "menu"
            log.info(f"Переключились на {self.navigation_pos}")
            self.work_with_menu()

    def work_with_leaderboard(self):
        if keyboard.is_pressed("shift"):
            self.navigation_pos = "menu"
            log.info(f"Переключились на {self.navigation_pos}")
            self.work_with_menu()

    def work_with_description(self):
        if keyboard.is_pressed("shift"):
            self.navigation_pos = "menu"
            log.info(f"Переключились на {self.navigation_pos}")
            self.work_with_menu()

    def choose_number(self):
        user_number = 0
        word_arr = []
        if user_number == 0:
            cprint("", attrs=["bold", "blink"])
            user_number = input(colored(" Введите четырехзначное число: ", color="light_magenta",
                                            on_color="on_grey", attrs=["bold", "blink"]))
            log.info(f"Введено число: {user_number}")
        while True:
            c = 0
            if str(user_number)[0] == "0":
                log.error(f"Ошибка: число не может начинаться с 0")
                cprint("", attrs=["bold", "blink"])
                cprint(" Ошибка: число не может начинаться с 0! ", color="light_red", on_color="on_grey",
                       attrs=["bold", "blink"])
                cprint("", attrs=["bold", "blink"])
                user_number = input(colored(" Введите четырехзначное число: ", color="light_magenta",
                                            on_color="on_grey", attrs=["bold", "blink"]))
                c += 1
            for i in str(user_number):
                if i.isalpha():
                    log.error(f"Ошибка: число не может состоять из букв")
                    cprint("", attrs=["bold", "blink"])
                    cprint(" Ошибка: число не может состоять из букв! ", color="light_red", on_color="on_grey",
                           attrs=["bold", "blink"])
                    cprint("", attrs=["bold", "blink"])
                    user_number = input(colored(" Введите четырехзначное число: ", color="light_magenta",
                                                    on_color="on_grey", attrs=["bold", "blink"]))
                    c += 1
                elif str(user_number).count(i) > 1:
                    log.error(f"Ошибка: цифры в числе повторяются")
                    cprint("", attrs=["bold", "blink"])
                    cprint(" Ошибка: цифры в числе повторяются! ", color="light_red", on_color="on_grey",
                           attrs=["bold", "blink"])
                    cprint("", attrs=["bold", "blink"])
                    user_number = input(colored(" Введите четырехзначное число: ", color="light_magenta",
                                                    on_color="on_grey", attrs=["bold", "blink"]))
                    c += 1
                elif len(str(user_number)) != 4:
                    log.error(f"Ошибка: число должно состоять из 4х цифр")
                    cprint("", attrs=["bold", "blink"])
                    cprint(" Ошибка: число должно состоять из 4х цифр! ", color="light_red", on_color="on_grey",
                           attrs=["bold", "blink"])
                    cprint("", attrs=["bold", "blink"])
                    user_number = input(colored(" Введите четырехзначное число: ", color="light_magenta",
                                                    on_color="on_grey", attrs=["bold", "blink"]))
                    c += 1
            if c == 0:
                break
        return user_number

    def make_number(self):
        seq = [x for x in range(1000, 10000) if len(set(str(x))) == 4]
        return random.choice(seq)

    def game_logic(self):
        bulls_cows = {"bulls": 0, "cows": 0}
        score = 0
        random_number = self.make_number()

        #print(random_number, user_number)
        while bulls_cows["bulls"] < 4:
            user_number = self.choose_number()
            bulls_cows = {"bulls": 0, "cows": 0}
            for i in range(len(str(random_number))):
                for j in range(len(str(user_number))):
                    if str(random_number)[i] == str(user_number)[j] and i == j:
                        bulls_cows["bulls"] += 1
                    elif str(random_number)[i] == str(user_number)[j] and i != j:
                        bulls_cows["cows"] += 1
            score += 1
            cprint(f"  Быки - {bulls_cows['bulls']}, Коровы - {bulls_cows['cows']}", color = "white", attrs=["bold", "blink"])
            cprint(f"  Попыток сделано: {score}", color="white", attrs=["bold", "blink"])
        log.info(f"Игра окончена. Попыток сделано: {score}")
        print_win()
        leaderboard_add(score)

game = Game()
game.work_with_menu()