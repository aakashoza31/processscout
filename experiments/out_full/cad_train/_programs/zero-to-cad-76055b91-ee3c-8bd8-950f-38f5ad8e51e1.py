import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_HEIGHT = 8.0
WALL_THICKNESS = 1.5
EDGE_CHAMFER = 0.5
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 5.0
HOLE_DIAMETER = 3.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 12.0
NOTCH_OFFSET_Y = 10.0
NOTCH_DEPTH_Y = 10.0
NOTCH_EXTENSION = 5.0
POCKET_X_START = PLATE_LENGTH / 2 - WALL_THICKNESS - POCKET_DEPTH
POCKET_X_END = PLATE_LENGTH / 2 - WALL_THICKNESS

plate = s3d.extrude("plate", s3d.poly([
    (-PLATE_LENGTH / 2, -PLATE_WIDTH / 2),
    ( PLATE_LENGTH / 2, -PLATE_WIDTH / 2),
    ( PLATE_LENGTH / 2, -PLATE_WIDTH / 2 + NOTCH_OFFSET_Y),
    ( PLATE_LENGTH / 2 + NOTCH_EXTENSION, -PLATE_WIDTH / 2 + NOTCH_OFFSET_Y),
    ( PLATE_LENGTH / 2 + NOTCH_EXTENSION, -PLATE_WIDTH / 2 + NOTCH_OFFSET_Y + NOTCH_DEPTH_Y),
    ( PLATE_LENGTH / 2, -PLATE_WIDTH / 2 + NOTCH_OFFSET_Y + NOTCH_DEPTH_Y),
    ( PLATE_LENGTH / 2, PLATE_WIDTH / 2),
    (-PLATE_LENGTH / 2, PLATE_WIDTH / 2),
]), PLATE_HEIGHT)
s3d.chamfer(plate, EDGE_CHAMFER)
pocket = s3d.at(s3d.box("pocket", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT + 2 * WALL_THICKNESS), x=(POCKET_X_START + POCKET_X_END) / 2, y=0, z=PLATE_HEIGHT / 2, ry=90)
s3d.cut(plate, pocket)
cols = math.floor((PLATE_LENGTH - 2 * WALL_THICKNESS) / HOLE_SPACING_X)
rows = math.floor((PLATE_WIDTH - 2 * WALL_THICKNESS) / HOLE_SPACING_Y)
x_start = -PLATE_LENGTH / 2 + WALL_THICKNESS + HOLE_SPACING_X / 2
y_start = -PLATE_WIDTH / 2 + WALL_THICKNESS + HOLE_SPACING_Y / 2
frames = []
for i in range(cols):
    for j in range(rows):
        x = x_start + i * HOLE_SPACING_X
        y = y_start + j * HOLE_SPACING_Y
        if -POCKET_WIDTH / 2 < x < POCKET_WIDTH / 2 and -POCKET_HEIGHT / 2 < y < POCKET_HEIGHT / 2:
            continue
        frames.append(s3d.Frame((x, y, 0)))
frames = frames[:47]
s3d.hole(plate, HOLE_DIAMETER, on=frames)