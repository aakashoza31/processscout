import sand3d as s3d

LENGTH = 772.6
WIDTH = 203.2
THICKNESS = 5
END_HEIGHT = 36.56

section = s3d.poly([(0, 0), (LENGTH, 0), (LENGTH, END_HEIGHT), (752.6, 17), (732.6, 8), (712.6, THICKNESS), (60, THICKNESS), (40, 8), (20, 17), (0, END_HEIGHT)], fillet=6)
board = s3d.extrude("board", section, WIDTH, on=s3d.Frame(origin=(-WIDTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))