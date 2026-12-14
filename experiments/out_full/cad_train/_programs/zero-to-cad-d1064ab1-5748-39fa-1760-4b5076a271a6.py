import sand3d as s3d

OUTER_RADIUS = 45
WALL_THICKNESS = 2
BASE_HEIGHT = 3
TOTAL_HEIGHT = 10
LIP_HEIGHT = 2
LIP_THICKNESS = 2
LIP_CHAMFER = 0.5
HOLE_DIAMETER = 2
HOLE_COLS = 12
HOLE_PATTERN_RADIUS = OUTER_RADIUS - WALL_THICKNESS - 5

body = s3d.cylinder("Cover", 2 * OUTER_RADIUS, TOTAL_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), TOTAL_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
base = s3d.cylinder("Base", 2 * OUTER_RADIUS, BASE_HEIGHT)
s3d.join(body, base)
lip = s3d.at(s3d.cylinder("Lip", 2 * (OUTER_RADIUS + LIP_THICKNESS), LIP_HEIGHT), z=TOTAL_HEIGHT)
s3d.join(body, lip)
s3d.chamfer(body, LIP_CHAMFER)
s3d.hole(body, HOLE_DIAMETER, depth=TOTAL_HEIGHT + LIP_HEIGHT + 2 * LIP_CHAMFER + 2, on=s3d.grid(1, HOLE_COLS, 0, 360 / HOLE_COLS))