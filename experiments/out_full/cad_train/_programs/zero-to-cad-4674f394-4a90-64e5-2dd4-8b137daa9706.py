import sand3d as s3d

OUTER_RADIUS = 30.0
HEIGHT = 20.0
BLIND_HOLE_RADIUS = 8.0
BLIND_HOLE_DEPTH = 15.0
RIB_OUTER_RADIUS = BLIND_HOLE_RADIUS + 4.0
RIB_HEIGHT = 2.0
CHAMFER_DISTANCE = 1.0
POCKET_WIDTH = 12.0
POCKET_HEIGHT = 8.0
POCKET_DEPTH = 4.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 3.0
TAB_THICKNESS = 2.0
TAB_LENGTH = 12.0
TAB_HEIGHT = 5.0

base = s3d.cylinder("base", OUTER_RADIUS * 2, HEIGHT)
s3d.hole(base, BLIND_HOLE_RADIUS * 2, depth=BLIND_HOLE_DEPTH, on=base.face("top"))
rib = s3d.tube("rib", RIB_OUTER_RADIUS * 2, BLIND_HOLE_RADIUS * 2, RIB_HEIGHT)
rib = s3d.at(rib, z=HEIGHT - RIB_HEIGHT)
s3d.join(base, rib)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=-BOSS_HEIGHT)
s3d.join(base, boss)
tab = s3d.box("side_tab", TAB_THICKNESS, TAB_LENGTH, TAB_HEIGHT)
tab = s3d.at(tab, x=OUTER_RADIUS - TAB_THICKNESS / 2, z=HEIGHT / 2 - TAB_HEIGHT / 2)
s3d.join(base, tab)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30.0)