import sand3d as s3d

OUTER_RADIUS = 40.0
LENGTH = 80.0
WALL_THICKNESS = 4.0
BASE_CHAMFER = 2.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 10.0
BOSS_OFFSET_X = 20.0
HOLE_DIAMETER = 5.0
HOLE_ROWS = 2
HOLE_COLS = 4
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
HOLE_MARGIN = 5.0

INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
HALF_LENGTH = LENGTH / 2
HOLE_EXTRA_DEPTH = WALL_THICKNESS + 2 * BASE_CHAMFER

housing = s3d.extrude("housing", s3d.poly([
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=0, end=180),
    (-INNER_RADIUS, 0),
    s3d.arc(center=(0, 0), r=INNER_RADIUS, start=180, end=0),
    (OUTER_RADIUS, 0),
]), LENGTH)

boss_center_y = INNER_RADIUS - BOSS_DIAMETER / 2
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=BOSS_OFFSET_X, y=boss_center_y, z=HALF_LENGTH - BOSS_HEIGHT / 2)
s3d.join(housing, boss)

s3d.hole(housing, HOLE_DIAMETER, depth=HOLE_EXTRA_DEPTH, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).turn(rx=90).move(z=HALF_LENGTH))