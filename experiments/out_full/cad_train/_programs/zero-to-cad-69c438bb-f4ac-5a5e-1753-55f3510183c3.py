import sand3d as s3d
import math

WIDTH = 80.0
DEPTH = 60.0
OUTER_HEIGHT = 12.0
WALL_THICKNESS = 4.0
HONEY_CELL_DIAMETER = 12.0
RECESS_RADIUS = 15.0
RECESS_DEPTH = 2.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING_X = 30.0
MOUNT_HOLE_SPACING_Y = 20.0

plate = s3d.extrude("Spacer", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER_DISTANCE), OUTER_HEIGHT)
spacing_x = HONEY_CELL_DIAMETER * 0.75
spacing_y = HONEY_CELL_DIAMETER * math.sqrt(3) / 2
cols = int((WIDTH - 2 * WALL_THICKNESS) // spacing_x) + 1
rows = int((DEPTH - 2 * WALL_THICKNESS) // spacing_y) + 1
for row in range(rows):
    y = -DEPTH / 2 + WALL_THICKNESS + row * spacing_y
    x0 = -WIDTH / 2 + WALL_THICKNESS + (row % 2) * spacing_x / 2
    frames = [s3d.Frame((x0 + i * spacing_x, y, 0)) for i in range(cols)]
    tool = s3d.extrude("hex cutter", s3d.polygon(6, HONEY_CELL_DIAMETER), OUTER_HEIGHT - WALL_THICKNESS / 2)
    s3d.cut(plate, s3d.at(tool, z=-WALL_THICKNESS / 2, on=frames))
s3d.pocket(plate, s3d.circle(RECESS_RADIUS * 2), depth=RECESS_DEPTH)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))