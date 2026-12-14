import sand3d as s3d

OUTER_DIAMETER = 70.0
BODY_HEIGHT = 30.0
WALL_THICKNESS = 3.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 10.0
FILLET_RADIUS = 2.0
NOTCH_WIDTH = 15.0
NOTCH_DEPTH = 5.0
HOLE_DIAMETER = 4.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_SPACING = 12.0

body = s3d.cylinder("body", OUTER_DIAMETER, BODY_HEIGHT)
cavity = s3d.cylinder("inner cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, BODY_HEIGHT - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
body = s3d.cut(body, cavity)
boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.at(boss, z=BODY_HEIGHT)
s3d.fillet(boss, FILLET_RADIUS, edges="top")
body = s3d.join(body, boss)
notch = s3d.box("notch", WALL_THICKNESS * 2 + 0.1, NOTCH_DEPTH, NOTCH_WIDTH)
notch = s3d.at(notch, x=(WALL_THICKNESS * 2 + 0.1) / 2, y=OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, z=BODY_HEIGHT - NOTCH_WIDTH / 2)
notch2 = s3d.copy(notch)
notch2 = s3d.at(notch2, y=-(OUTER_DIAMETER / 2 - WALL_THICKNESS / 2))
body = s3d.cut(body, notch, notch2)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))