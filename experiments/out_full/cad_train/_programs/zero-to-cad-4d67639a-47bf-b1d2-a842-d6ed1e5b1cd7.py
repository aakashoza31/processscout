import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 30.0
POCKET_LENGTH = 60.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 10.0
WEB_WIDTH = 20.0
WEB_HEIGHT = BLOCK_HEIGHT - POCKET_DEPTH
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 8.0
CLEARANCE_HOLE_DIAMETER = 6.0
HOLE_SPACING = 20.0
FILLET_RADIUS = 2.0

base = s3d.extrude("result", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_HEIGHT)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH, r=FILLET_RADIUS), depth=POCKET_DEPTH, on=base.face("top"))
web = s3d.extrude("web", s3d.rect(WEB_WIDTH, WEB_WIDTH, r=FILLET_RADIUS), WEB_HEIGHT)
web = s3d.at(web, z=BLOCK_HEIGHT - WEB_HEIGHT)
s3d.join(base, web)
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
boss = s3d.at(boss, z=BLOCK_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))