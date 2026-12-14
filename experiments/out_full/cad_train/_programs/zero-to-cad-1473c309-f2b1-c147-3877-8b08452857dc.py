import sand3d as s3d
OUTER_RADIUS = 30.0
BODY_HEIGHT = 8.0
LIP_HEIGHT = 2.0
LIP_EXTENSION = 3.0
SCREW_HOLE_DIAMETER = 3.0
CBORE_DIAMETER = 5.5
CBORE_DEPTH = 2.5
CHAMFER_DISTANCE = 0.8
BOSS_WIDTH = 12.0
BOSS_DEPTH = 4.0
body = s3d.cylinder("Part", 2 * OUTER_RADIUS, BODY_HEIGHT)
lip = s3d.at(s3d.cylinder("Lip", 2 * (OUTER_RADIUS + LIP_EXTENSION), LIP_HEIGHT), z=BODY_HEIGHT)
body = s3d.join(body, lip)
s3d.hole(body, SCREW_HOLE_DIAMETER, depth=BODY_HEIGHT + LIP_HEIGHT + BOSS_DEPTH)
s3d.hole(body, SCREW_HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH))
boss = s3d.at(s3d.box("Boss", BOSS_WIDTH, BOSS_WIDTH, BOSS_DEPTH), z=BODY_HEIGHT + LIP_HEIGHT)
boss = s3d.chamfer(boss, CHAMFER_DISTANCE, edges="top")
body = s3d.join(body, boss)