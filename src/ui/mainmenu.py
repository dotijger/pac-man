from .scene import Scene

class Palette():

class MenuScene(Scene):
    
    def __init__(self) -> None:
        super().__init__()
        self.start: bool = True
        self.objects: list[UIObject] = []
        self.mouse_input: bool = False
        self.buttons: dict[str, Scene] = {}

    def handle_event(self, event: pg.event.Event) -> None:
        if event.type == pg.MOUSEMOTION:
        # all mouse events
            if not self.mouse_input:
                # deselect all buttons
                self.mouse_input = True
        elif event.type == pg.KEYDOWN:
        # all key events
            if not self.mouse_input:
                if event.key == pg.K_RETURN:
                    # ask manager to switch to whatever has been selected
            self.mouse_input = False
            # select first button
            # keep reading / waiting for more input


        # handle mouse positions and call update / draw ?

    def update(self, dt: float) -> None:
        for obj in self.objects:
            obj.update(dt)
        # not much, if we do an animation on the main menu (which would be fun)
        # then this is where that animation would be updating

    def draw(self, screen: pg.Surface) -> None:
        if self.start:
            # set background: screen.blit(...)
            # set up all objects and draw
            self.start = False
        else:
            for obj in self.objects:
                obj.draw(screen)
        # draw background (once)
        # for loop for all objects/widgets in scene
