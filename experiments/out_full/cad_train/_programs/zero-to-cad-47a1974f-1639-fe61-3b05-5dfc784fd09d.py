import sand3d as s3d

OUTER_RADIUS = 45
COVER_HEIGHT = 20
LIP_THICKNESS = 4
LIP_HEIGHT = 3
WALL_THICKNESS = 2
VENT_HOLE_DIAMETER = 2
VENT_HOLE_SPACING = 8
VENT_ROWS = 4
VENT_COLS = 6
CHAMFER_SIZE = 0.5
CENTRAL_BOSS_RADIUS = 8
CENTRAL_BOSS_HEIGHT = 4

base = s3d.cylinder("cover", 2 * OUTER_RADIUS, COVER_HEIGHT)
lip = s3d.at(s3d.cylinder("lip", 2 * (OUTER_RADIUS + LIP_THICKNESS), LIP_HEIGHT), z=COVER_HEIGHT)
s3d.join(base, lip)
s3d.chamfer(base, CHAMFER_SIZE, angle=1)

lower_cavity = s3d.at(s3d.cylinder("lower cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), COVER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(base, lower_cavity)
upper_cavity_height = LIP_HEIGHT - WALL_THICKNESS
upper_cavity = s3d.at(s3d.cylinder("upper cavity", 2 * (OUTER_RADIUS + LIP_THICKNESS - WALL_THICKNESS), upper_cavity_height), z=COVER_HEIGHT)
s3d.cut(base, upper_cavity)

boss = s3d.at(s3d.cylinder("central boss", 2 * CENTRAL_BOSS_RADIUS, CENTRAL_BOSS_HEIGHT), z=COVER_HEIGHT + LIP_HEIGHT - CENTRAL_BOSS_HEIGHT)
s3d.join(base, boss)

vents = s3d.grid(VENT_COLS, VENT_ROWS, VENT_HOLE_SPACING, VENT_HOLE_SPACING)
s3d.hole(base, VENT_HOLE_DIAMETER, depth=2 * WALL_THICKNESS, on=vents)