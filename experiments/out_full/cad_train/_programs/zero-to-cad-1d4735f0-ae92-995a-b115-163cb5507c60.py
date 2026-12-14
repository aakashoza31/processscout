import sand3d as s3d

OUTER_DIAMETER = 80.0
HEIGHT = 30.0
WALL_THICKNESS = 2.0
VENT_DIAMETER = 5.0
VENT_ROWS = 4
VENT_COLUMNS = 6
VENT_SPACING = 10.0
CHAMFER_DISTANCE = 1.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0

body = s3d.at(s3d.cylinder("body", OUTER_DIAMETER, HEIGHT), z=BOSS_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity tool", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=BOSS_HEIGHT + WALL_THICKNESS)
s3d.cut(body, cavity)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(body, boss)
s3d.hole(body, VENT_DIAMETER, on=s3d.grid(VENT_COLUMNS, VENT_ROWS, VENT_SPACING, VENT_SPACING))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=45)
