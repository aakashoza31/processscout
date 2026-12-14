import sand3d as s3d

X_LEFT = -128.21
X_RIGHT = 125.79
Y_FRONT = -8.19
Y_BACK = 17.21
HEIGHT = 25.4
WALL_THICKNESS = 2.54
HOLE_DIAMETER = 3.175

LENGTH = X_RIGHT - X_LEFT
WIDTH = Y_BACK - Y_FRONT
WALL_Y = WIDTH / 2 - WALL_THICKNESS / 2

base = s3d.box("base", LENGTH, WIDTH, WALL_THICKNESS)
wall = s3d.at(s3d.box("wall", LENGTH, WALL_THICKNESS, HEIGHT), y=WALL_Y)
part = s3d.join(base, wall)

# Base flange hole centres (x, y), measured from the source and rounded to 0.01 mm.
BASE_HOLE_CENTRES = [(63.50, 6.79), (0, 6.79), (-64.71, 6.79)]
s3d.hole(part, HOLE_DIAMETER, on=BASE_HOLE_CENTRES)

# Upright flange hole centres (x, z), measured from the source and rounded to 0.01 mm.
WALL_HOLE_FRAMES = [
    s3d.Frame((-43.24, WALL_Y, 17.11), normal=(0, -1, 0), up=(0, 0, 1)),
    s3d.Frame((-43.24, WALL_Y, 8.64), normal=(0, -1, 0), up=(0, 0, 1)),
    s3d.Frame((32.96, WALL_Y, 17.11), normal=(0, -1, 0), up=(0, 0, 1)),
    s3d.Frame((32.96, WALL_Y, 8.64), normal=(0, -1, 0), up=(0, 0, 1)),
]
s3d.hole(part, HOLE_DIAMETER, on=WALL_HOLE_FRAMES)