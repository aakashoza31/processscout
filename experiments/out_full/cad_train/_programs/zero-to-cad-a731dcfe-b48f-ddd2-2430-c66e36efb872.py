import sand3d as s3d

OUTER_RADIUS = 30
WALL_THICKNESS = 3
HEIGHT = 40
BOSS_HEIGHT = 10
BOSS_RADIUS = 8
CHAMFER_DISTANCE = 1.5
INTERNAL_VOID_RADIUS = 5
VOID_DEPTH = 20

LOWER_HEIGHT = HEIGHT - BOSS_HEIGHT
VOID_CENTER_X = OUTER_RADIUS - WALL_THICKNESS / 2
CUTTER_EXTRA_DEPTH = 1

body = s3d.tube("lower annulus", OUTER_RADIUS * 2, WALL_THICKNESS * 2, LOWER_HEIGHT)
flange = s3d.at(s3d.cylinder("top flange", OUTER_RADIUS * 2, BOSS_HEIGHT), z=LOWER_HEIGHT)
s3d.join(body, flange)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=HEIGHT)
s3d.chamfer(boss, CHAMFER_DISTANCE, edges="top")
s3d.join(body, boss)
void = s3d.at(s3d.cylinder("blind void", INTERNAL_VOID_RADIUS * 2, VOID_DEPTH + CUTTER_EXTRA_DEPTH), x=VOID_CENTER_X, z=HEIGHT - VOID_DEPTH)
s3d.cut(body, void)