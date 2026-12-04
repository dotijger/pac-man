import sys

from .assets import Assets # to do
from .game import GameEngine
from .parsing import parse_config, GameConfig # to do
from .error import ParsingError, PacManError, UIError # to do


def pac_man() -> int:
    """Parses the command line input and runs the game. Maps the outcome
    to a process exit code.

    Returns: 0 on succes, 1 on a defined error or unexpected error, 
    130 when the user interrupts with Ctrl+C"""
    if len(sys.argv) != 2:
        print("Pac-Man needs a config.json, wrong usage."
              "\nExample usage: ./pac-man.py config.json")
    try:
        config: GameConfig = parse_config(sys.argv[1]) 
    except ParsingError as e:
        print(e)
        return 1
    title: str = 'Pac-Man'
    try:
        assets: Assets = Assets()
        game = GameEngine(title, config, assets)
        game.run()
    except (PacManError, UIError) as e:
        print(e)
        return 1
    except KeyBoardInterrupt:
        print("Pac-Man was stopped abruptly.")
        return 130
    except Exception as e:
        print(f"An unexpected error occured: {e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(pac_man())
