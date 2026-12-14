import sand3d as s3d
import math

WIDTH = 80.0
DEPTH = 50.0
THICKNESS = 2.0
CHAMFER = 0.5
MARGIN = 5.0
CELL_RADIUS = 3.0
ROWS = 8
COLS = 10
SLOT_LENGTH = 10.0
SLOT_WIDTH = 3.0

plate = s3d.box("Plate", WIDTH, DEPTH, THICKNESS)
s3d.chamfer(plate, CHAMFER, angle=45)
slot_frames = [s3d.Frame((0, DEPTH / 2 - MARGIN / 2, 0)), s3d.Frame((0, -(DEPTH / 2 - MARGIN / 2), 0)), s3d.Frame((WIDTH / 2 - MARGIN / 2, 0, 0)), s3d.Frame((-(WIDTH / 2 - MARGIN / 2), 0, 0))]
slots = s3d.extrude("slot cutters", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + 2 * CHAMFER, both=True)
s3d.cut(plate, s3d.at(slots, on=slot_frames))
spacing_x = 1.5 * CELL_RADIUS
spacing_y = math.sqrt(3) * CELL_RADIUS
hex_diameter = CELL_RADIUS
hole_frames = []
for row in range(ROWS):
    y = -(ROWS - 1) * spacing_y / 2 + row * spacing_y
    offset = (row % 2) * spacing_x / 2
    for col in range(COLS):
        x = -(COLS - 1) * spacing_x / 2 + col * spacing_x + offset
        if abs(x) <= WIDTH / 2 - MARGIN and abs(y) <= DEPTH / 2 - MARGIN:
            hole_frames.append(s3d.Frame((x, y, 0)))
s3d.hole(plate, hex_diameter, on=hole_frames)
