from .display import Display


def main() -> None:
    screen = Display('This is a test window.')
    self.screen.draw_centered_text('hahaha am i centered?', 500, 500, False)

if __name__ == "__main__":
    main()
