import csv

from termcolor import cprint, colored
import os
import logging.config
from libraries.log_settings import log_config

logging.config.dictConfig(log_config)
log = logging.getLogger("bulls_n_cows")

def print_leaderboard():
    cprint("", attrs=["bold", "blink"])
    cprint(" Таблица лидеров: ", color="light_magenta", on_color="on_grey", attrs=["bold", "blink"])
    if os.path.getsize("../bulls_n_cows/database/leaderboard.csv") == 0:
        cprint("  Таблица лидеров пуста", color = "light_red", attrs = ["bold", "blink"])
    else:
        with open("../bulls_n_cows/database/leaderboard.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=" ")
            count = 0
            for row in reader:
                count += 1
                cprint(f"  {count}) Имя: {row['name']} | Попыток: {row['score']}", color="white", attrs=["bold", "blink"])

    cprint("", attrs=["bold", "blink"])
    cprint(" Для выхода в меню нажмите SHIFT ", color="light_magenta", on_color="on_grey", attrs=["bold", "blink"])
    cprint("", attrs=["bold", "blink"])

def leaderboard_add(score):
    leaderboard_name = input(colored(" Для добавления результата в таблицу лидеров введите ваше имя: ",
                                     color="light_magenta", on_color="on_grey", attrs=["bold", "blink"]))
    with open("../bulls_n_cows/database/leaderboard.csv", "a", newline="") as f:
        writer = csv.DictWriter(f, delimiter=" ", fieldnames=["name", "score"])
        if os.path.getsize("../bulls_n_cows/database/leaderboard.csv") == 0:
            writer.writeheader()
        writer.writerow({"name": leaderboard_name, "score": score})

    log.info(f"Выполнена запись в файл: {leaderboard_name} {score}")

    cprint("", attrs=["bold", "blink"])
    cprint(" Для выхода в меню нажмите SHIFT ", color="light_magenta", on_color="on_grey", attrs=["bold", "blink"])
    cprint("", attrs=["bold", "blink"])