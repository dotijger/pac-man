from mazegen import MazeGenerator

def main():
    w = 10
    h = 10
    entry = (w // 2, h // 2)
    mg = MazeGenerator(w, h, entry, entry)
    mg.generate()
    print(mg.maze)

if __name__ == "__main__":
    main()
