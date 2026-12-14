import sand3d as s3d
LENGTH = 100.0
HEIGHT = 20.0
WIDTH = 10.0
WALL_THICKNESS = 1.5
CHAMFER_SIZE = 0.8
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = HEIGHT - 2 * WALL_THICKNESS - 4.0
GROOVE_LENGTH = LENGTH - 10.0
HOLE_DIAMETER = 2.5
HOLE_DEPTH = 5.0
NUM_HOLES = 4
HOLE_SPACING = (LENGTH - 20.0) / (NUM_HOLES - 1)
INNER_LENGTH = LENGTH - 2 * WALL_THICKNESS
INNER_HEIGHT = HEIGHT - 2 * WALL_THICKNESS
INNER_WIDTH = WIDTH - 2 * WALL_THICKNESS
GROOVE_Y = -HEIGHT / 2 + WALL_THICKNESS + GROOVE_DEPTH / 2

body = s3d.box("Guide rail", LENGTH, HEIGHT, WIDTH)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
cavity = s3d.at(s3d.box("Interior cavity", INNER_LENGTH, INNER_HEIGHT, INNER_WIDTH), z=WALL_THICKNESS)
s3d.chamfer(cavity, CHAMFER_SIZE, angle=30)
s3d.cut(body, cavity)
hole_plane = s3d.Frame((0, HEIGHT / 2, WIDTH / 2), normal=(0, 1, 0), up=(0, 0, 1))
hole_frames = s3d.grid(NUM_HOLES, 1, HOLE_SPACING, on=hole_plane)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=hole_frames)