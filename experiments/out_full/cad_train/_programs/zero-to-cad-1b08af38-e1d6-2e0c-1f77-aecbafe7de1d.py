import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
THICKNESS = 10.0
CORNER_FILLET = 2.0
SIDE_NOTCH_WIDTH = 15.0
SIDE_NOTCH_DEPTH = 8.0
BOSS_RADIUS = 20.0
BOSS_HEIGHT = 12.0
EDGE_CHAMFER = 0.5
DETENT_WIDTH = 12.0
DETENT_DEPTH = 3.0
BLIND_HOLE_DIAMETER = 14.0
BLIND_HOLE_DEPTH = 8.0

base = s3d.extrude("Base", s3d.rect(WIDTH, DEPTH, r=CORNER_FILLET), THICKNESS)
s3d.pocket(base, s3d.rect(SIDE_NOTCH_WIDTH, SIDE_NOTCH_DEPTH), depth=THICKNESS / 2, on=base.face("top"))
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
boss = s3d.chamfer(boss, EDGE_CHAMFER, edges="top", angle=30)
boss = s3d.at(boss, z=THICKNESS)
s3d.join(base, boss)
s3d.pocket(base, s3d.rect(DETENT_WIDTH, BOSS_RADIUS * 2), depth=DETENT_DEPTH, on=base.face("top"))
s3d.hole(base, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=base.face("top"))