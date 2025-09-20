from termcolor import cprint, colored

def print_menu():
    cprint(" Добро пожаловать в игру Быки и Коровы ", color="light_magenta", on_color="on_grey",
           attrs=["bold", "blink"])
    cprint("", attrs=["bold", "blink"])
    cprint(" Меню: ", color="light_magenta", on_color="on_grey", attrs=["bold", "blink"])
    cprint("  1. Начать игру    ", color = "white", attrs=["bold", "blink"])
    cprint("  2. Таблица лидеров    ", color = "white", attrs=["bold", "blink"])
    cprint("  3. Описание игры    ", color = "white", attrs=["bold", "blink"])
    cprint("  4. Выйти из игры    ", color="white", attrs=["bold", "blink"])
    cprint("", attrs=["bold", "blink"])

def print_descrption():
    cprint("", attrs=["bold", "blink"])
    cprint(" Описание: ", color="light_magenta", on_color="on_grey", attrs=["bold", "blink"])
    cprint("  В данной игре вам необходимо отгадать \n  четырехзначеное число, которое сгенерирует наша система.",
           color = "white",attrs=["bold", "blink"])
    cprint("  Далее компьютер сообщит о количестве быков и коров в названном числе.\n",
           color = "white", attrs=["bold", "blink"])
    cprint("  Бык - цифра есть в сгенерированном числе и стоит на той же позиции.       ", on_color="on_grey",
           color = "white", attrs=["bold", "blink"])
    cprint("  Корова - цифра есть в сгенерированном числе, но стоит на другой позиции.  ", on_color="on_grey",
           color = "white", attrs=["bold", "blink"])
    cprint("", attrs=["bold", "blink"])
    cprint(" Пример вывода сообщения: ", color="light_magenta", on_color="on_grey", attrs=["bold", "blink"])
    cprint("  быки - 1, коровы - 1    \n", color = "white", attrs=["bold", "blink"])
    cprint(" Для выхода в меню нажмите SHIFT ", color="light_magenta", on_color="on_grey", attrs=["bold", "blink"])
    cprint("", attrs=["bold", "blink"])

def print_win():
    cprint("", attrs=["bold", "blink"])
    cprint(" Число отгадано! ", color="light_green", on_color="on_grey", attrs=["bold", "blink"])
    cprint("", attrs=["bold", "blink"])