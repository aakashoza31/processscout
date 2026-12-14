import sand3d as s3d

WIDTH = 30.0
DEPTH = 30.0
BOTTOM_LEVEL = -3.0
TOP_LEVEL = 40.0
WALL_THICKNESS = 3.0
SIDE_INNER = WIDTH / 2.0 - WALL_THICKNESS
CORNER_RADIUS = 5.0
HOLE_RADIUS = 6.0
HOLE_HEIGHT = 28.0
HOLE_DEPTH_POSITION = DEPTH / 2.0
HEIGHT = TOP_LEVEL - BOTTOM_LEVEL

bracket = s3d.box("Bracket", WIDTH, DEPTH, HEIGHT)
inside = s3d.at(s3d.box("Inside", 2.0 * SIDE_INNER, DEPTH + 2.0, HEIGHT - WALL_THICKNESS), z=2.0 * WALL_THICKNESS)
s3d.cut(bracket, inside)
s3d.hole(bracket, 2.0 * HOLE_RADIUS, on=[s3d.Frame((-WIDTH / 2.0, 0, HOLE_HEIGHT), normal=(1, 0, 0)), s3d.Frame((WIDTH / 2.0, 0, HOLE_HEIGHT), normal=(-1, 0, 0))])