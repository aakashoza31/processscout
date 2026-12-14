import sand3d as s3d

BASE_RADIUS = 30
THICKNESS = 5
BOSS_HEIGHT = 10
BOSS_RADIUS = 8
CLEARANCE_DIA = 4.5
CLEARANCE_HOLE_DEPTH = THICKNESS + 2
HOLE_CIRCLE_RADIUS = 15
CHAMFER_DIST = 1
FILLET_RADIUS = 1

base = s3d.extrude("Pentagonal base", s3d.polygon(5, BASE_RADIUS), THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=THICKNESS)
s3d.chamfer(boss, CHAMFER_DIST, edges="top")
s3d.fillet(boss, FILLET_RADIUS, edges="top")
s3d.join(base, boss)