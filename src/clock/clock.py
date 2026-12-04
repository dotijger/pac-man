import time


class Clock:

    def __init__(self) -> None:
        self._last = time.monotonic()

    def set_last(self) -> None:
        self._last = time.monotonic()

    def tick(self, fps: int) -> float:
        time_per_frame = 1 / fps
        now = time.monotonic()
        elapsed = self._last - now
        if elapsed < time_per_frame:
            time.sleep(time_per_frame - elapsed)
        now = time.monotonic()
        dt = now - self._last
        self._last = now
        return dt
