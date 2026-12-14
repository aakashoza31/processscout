import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_HEIGHT = 50.0
FLANGE_WIDTH = 80.0
WEB_THICKNESS = 10.0
FLANGE_THICKNESS = 12.0
CHAMFER_DIST = 2.0
HOLE_DIA = 8.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_SPACING = 30.0
BOSS_WIDTH = 20.0
BOSS_THICK = 8.0
BOSS_HEIGHT = 6.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 15.0
SLOT_DEPTH = 8.0

web = s3d.box("H section", WEB_THICKNESS, CHANNEL_HEIGHT, CHANNEL_LENGTH)
top_flange = s3d.box("Top flange", FLANGE_WIDTH, FLANGE_THICKNESS, CHANNEL_LENGTH)
top_flange = s3d.at(top_flange, y=CHANNEL_HEIGHT / 2 - FLANGE_THICKNESS / 2)
bottom_flange = s3d.box("Bottom flange", FLANGE_WIDTH, FLANGE_THICKNESS, CHANNEL_LENGTH)
bottom_flange = s3d.at(bottom_flange, y=-CHANNEL_HEIGHT / 2 + FLANGE_THICKNESS / 2)
s3d.join(web, top_flange, bottom_flange)
s3d.chamfer(web, CHAMFER_DIST, angle=30)
s3d.hole(web, HOLE_DIA, depth=WEB_THICKNESS + CHAMFER_DIST, on=s3d.Frame((0, 0, CHANNEL_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(web, MOUNT_HOLE_DIA, depth=FLANGE_THICKNESS + CHAMFER_DIST, on=[s3d.Frame((x, y, CHANNEL_LENGTH / 2), normal=(0, 1, 0), up=(0, 0, 1)) for y in (CHANNEL_HEIGHT / 2 - FLANGE_THICKNESS / 2, -CHANNEL_HEIGHT / 2 + FLANGE_THICKNESS / 2) for x in (-MOUNT_HOLE_SPACING / 2, MOUNT_HOLE_SPACING / 2)])
boss = s3d.box("Web boss", BOSS_WIDTH, BOSS_THICK, BOSS_HEIGHT)
boss = s3d.at(boss, z=CHANNEL_LENGTH - BOSS_HEIGHT)
s3d.join(web, boss)
slot = s3d.box("Side relief cutter", SLOT_DEPTH, SLOT_WIDTH, SLOT_HEIGHT)
slot = s3d.at(slot, x=-WEB_THICKNESS / 2 + SLOT_DEPTH / 2, z=CHANNEL_LENGTH - SLOT_HEIGHT / 2)
s3d.cut(web, slot)