01-12-2026

ODIN
- base 'backend' (but actually more base for game engine / scene setup)
    - class Scene, class SceneManager, game.py barebones (class GameEngine with a simple __init__ and run() that
    will need to be heavily edited as codebase grows)
- started on parsing

02-12-2026

ODIN
- work on button UI objects, buttonrow, panel objects
- a lot of work on how to calculate the layout of the window, pixels,
dimensions, etc. both research, trial error in tiled (program) as well as rewriting
dataclasses (that hold pg.Rect objects for all the different panels)

TOGETHER
- meeting on campus on design and ideas on project

03-12-2026

ODIN
- clock.py (simple Clock object for game engine loop functionality)
- error.py (simple pacman project errors)
- graphics module (class Display that 'wraps' pygame functions so use of pygame is 
transparent and comparison to MLX is easy for evaluations)


04-12-2026

ODIN
- text.py (class Text for language support / flexible in game text editing)
- assets (mainly assets.py, as well as organizing and prepping images to be used -- flipping pngs and pre-slicing
as functionality pygame has been significantly reduced due to new project constraint, also writing
down all text keys and subsequently producing game_text.csv with help of claude)
- wrote a __main__.py on dev/main as an entry point for the program, for future development / testing 


07-12-2026

ODIN
- wrote highscore class
- wrote parse_config and GameConfig
- started on textrenderer concept, had to change a few paths in assets.py

09-12-2026

ODIN
- merged feat/error, feat/parser, feat/highscore, feat/text and feat/graphics_lib into main

10-12-2026

ODIN
- parser now ignores unknown keys and handles python comments
- removed pycache files

11-12-2026

ODIN
- integrated textrenderer into display, renamed Image -> Surface for pg.Surface, first test runs of display
- fixed uv lock merge conflict, display now usable
- started startscene
- fixed rect functionality, added inflate method to rect for ui layout
- new version of the base object, button objects (brought over from feat/button with the renewed object setup)
- made focused text an attribute
- added LevelConfig class to parsing

12-12-2026

ODIN
- cleaned up util functions
- working start scene

14-12-2026

ODIN
- merged startscene into main

15-12-2026

ODIN
- started main menu

16-12-2026

ODIN
- menu scene (barebones, animation etc still to do), functional buttons, vocab usage so game can start in multiple languages
- fixed bug so the focused button gets activated correctly
- pacman animation in menu title

17-12-2026

ODIN
- merged mainmenu-v2 into main

18-12-2026

TOGETHER: meeting on campus to discuss base object implementation and how to bond work together

19-12-2026

ODIN
- started gamescene
- notes on and refinement of base object classes
- collision changed to a mixin, removed some abstract methods
- reworked base SceneManager, added Context class and registry
- fixed type hinting, added context to build() in base Scene

21-12-2026

ODIN
- merged feat/gamescene and feat/base_objects into main
