import sand3d as s3d

HALF_WIDTH = 61.6458
HALF_HEIGHT = 30.8229
CORNER_RADIUS = 6.35
DEPTH = 127.0
HOLE_RADIUS = 3.14
HOLE_COLUMNS = 7
HOLE_ROWS = 7
HOLE_X_START = -54.44
HOLE_Y_START = 26.35
HOLE_X_PITCH = 18.32
HOLE_Y_PITCH = 8.63
COLUMN_Y_DRIFT = 0.00583
ROW_X_DRIFT = 0.0297

body = s3d.extrude("Block", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=CORNER_RADIUS), DEPTH)
cutters = s3d.extrude("Hexagonal cutters", s3d.polygon(6, 2 * HOLE_RADIUS), DEPTH + 2)
cutters = s3d.at(cutters, x=HOLE_X_START + (HOLE_COLUMNS - 1) * HOLE_X_PITCH / 2 + (HOLE_ROWS - 1) * ROW_X_DRIFT / 2, y=HOLE_Y_START - (HOLE_ROWS - 1) * HOLE_Y_PITCH / 2 + (HOLE_COLUMNS - 1) * COLUMN_Y_DRIFT / 2, z=-1, rz=54)
frames = s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_X_PITCH, HOLE_Y_PITCH)
cutters = s3d.at(cutters, on=frames)
s3d.cut(body, cutters)
