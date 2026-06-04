from __future__ import annotations

import os
import sys
from random import randint
from time import sleep


# Valen hålls som enkla strängar för att vara kursvänligt.
CHOICES = ("rock", "paper", "scissors")

# ASCII art (enligt uppgiften). Vi visar dessa vid "loading" och resultat.
ASCII_ART = {
    "rock": r"""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""".strip("\n"),
    "paper": r"""
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
""".strip("\n"),
    "scissors": r"""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""".strip("\n"),
}

LOGO = r"""
                                                                                   ███

███████╗████████╗███████╗███╗   ██╗   •   ███████╗ █████╗ ██╗  ██╗   •   ██████╗  █████╗ ███████╗███████╗
██╔════╝╚══██╔══╝██╔════╝████╗  ██║   •   ██╔════╝██╔══██╗╚██╗██╔╝   •   ██╔══██╗██╔══██╗██╔════╝██╔════╝
███████╗   ██║   █████╗  ██╔██╗ ██║   •   ███████╗███████║ ╚███╔╝    •   ██████╔╝███████║███████╗█████╗
╚════██║   ██║   ██╔══╝  ██║╚██╗██║   •   ╚════██║██╔══██║ ██╔██╗    •   ██╔═══╝ ██╔══██║╚════██║██╔══╝
███████║   ██║   ███████╗██║ ╚████║   •   ███████║██║  ██║██╔╝ ██╗   •   ██║     ██║  ██║███████║███████╗
╚══════╝   ╚═╝   ╚══════╝╚═╝  ╚═══╝   •   ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝   •   ╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝

                           STEN  •  SAX  •  PÅSE
""".strip("\n")


def getwch() -> str:
    """
    Läser en tangent utan input().
    Windows: använder msvcrt.getwch() (det som ofta kallas getwch i kursmaterial).
    """
    try:
        import msvcrt  # type: ignore
    except Exception:
        # Kursen verkar vara Windows-baserad, men om någon kör fel OS:
        # Vi faller tillbaka på input-liknande beteende istället för att krascha.
        return sys.stdin.read(1)

    ch = msvcrt.getwch()
    # Specialtangenter kan ge en "prefix"-kod följt av nästa kod.
    # Vi sväljer den andra koden för att inte råka tolka t.ex. piltangenter som val.
    if ch in ("\x00", "\xe0"):
        _ = msvcrt.getwch()
        return ""
    return ch


def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def _supports_ansi() -> bool:
    # Windows Terminal + nyare konsoler klarar ANSI. Äldre kan strula.
    # Vi håller det enkelt: om vi inte är i en TTY så kör vi utan färg.
    return sys.stdout.isatty()


def color(text: str, code: str) -> str:
    if not _supports_ansi():
        return text
    return f"\x1b[{code}m{text}\x1b[0m"


def bold(text: str) -> str:
    return color(text, "1")


def red(text: str) -> str:
    return color(text, "31")


def green(text: str) -> str:
    return color(text, "32")


def yellow(text: str) -> str:
    return color(text, "33")


def cyan(text: str) -> str:
    return color(text, "36")


def yellow_bold(text: str) -> str:
    return color(text, "1;33")


def normalize_key(key: str) -> str:
   
    if not key:
        return ""
    return key.strip().lower()


def key_to_choice(key: str) -> str | None:
    """
    Returnerar 'rock'/'paper'/'scissors' eller None om tangenten inte är ett val.
    Tillåter 1-3 och R/P/S.
    """
    k = normalize_key(key)
    if k == "1" or k == "r":
        return "rock"
    if k == "2" or k == "p":
        return "paper"
    if k == "3" or k == "s":
        return "scissors"
    return None


def random_choice() -> str:
    return CHOICES[randint(0, 2)]


def outcome(player: str, computer: str) -> str:
    """
    Returnerar: 'win', 'lose', 'draw'
    """
    if player == computer:
        return "draw"

    wins_against = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper",
    }
    return "win" if wins_against[player] == computer else "lose"


def choice_label(choice: str) -> str:
 
    if choice == "rock":
        return "Sten"
    if choice == "paper":
        return "Påse"
    return "Sax"


def print_header() -> None:
    print(bold(cyan("STEN • SAX • PÅSE")))
    print(cyan("-" * 40))

def print_logo() -> None:
    print(bold(cyan(LOGO)))
    print(cyan("-" * 40))


def print_instructions() -> None:
    print("Välj med:")
    print(f"- {bold('1')} eller {bold('R')} = Rock (Sten)")
    print(f"- {bold('2')} eller {bold('P')} = Paper (Påse)")
    print(f"- {bold('3')} eller {bold('S')} = Scissors (Sax)")
    print()
    print(f"Extra: {bold('N')} = nytt spel, {bold('Q')} = avsluta")


def show_start_screen() -> None:
    clear_screen()
    print_logo()
    print()
    print("Tryck en tangent för att börja (eller Q för att avsluta).")


def print_scoreboard(wins: int, losses: int, draws: int) -> None:
    total = wins + losses + draws
    print()
    print(cyan("-" * 40))
    print(
        f"Ronder: {bold(str(total))} | "
        f"Vinst: {green(str(wins))} | "
        f"Förlust: {red(str(losses))} | "
        f"Oavgjort: {yellow(str(draws))}"
    )
    print(cyan("-" * 40))


def print_round_result(player: str, computer: str, result: str) -> None:
    p = choice_label(player)
    c = choice_label(computer)

    if result == "win":
        result_text = green("DU VANN!")
    elif result == "lose":
        result_text = red("DU FÖRLORADE!")
    else:
        result_text = yellow("OAVGJORT!")

    print()
    print(f"{yellow_bold('Du valde')}: {bold(p)}")
    print(ASCII_ART[player])
    print()
    print(f"{yellow_bold('Claude Opus 4.7 valde')}: {bold(c)}")
    print(ASCII_ART[computer])
    print(f"Resultat: {bold(result_text)}")


def print_invalid_key_message() -> None:
    print()
    print(yellow("Ogiltig tangent. Välj 1-3 eller R/P/S. (N = nytt, Q = avsluta)"))


def show_loading_screen(player_choice: str) -> None:
    """
    En enkel "loading" innan vi visar resultatet.
    Visar ASCII-bilden på spelarens val och en liten nedräkning.
    """
    frames = ("rock", "paper", "scissors", "rock", "paper", "scissors")
    for f in frames:
        clear_screen()
        print_header()
        print()
        print(ASCII_ART[f])
        sleep(0.12)

