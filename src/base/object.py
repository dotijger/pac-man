
class BaseDraw:
    .rect
    def draw


class BaseInteractable:
    def handle_xyz


class BaseMovable:
    .direction tuple[int, int] (0, -1), (0, 1), (-1, 0), (1, 0) (UP, DOWN, LEFT, RIGHT)
    def move


class BaseCollision:
    .Vector2 pos
    .rect (from BaseDraw)
    def collision
        -> rect.contains(x, y)
    def vector_to_pixel
        -> gets x, y pixels from vector2 pos 
