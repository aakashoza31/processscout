import sand3d as s3d

BODY_LENGTH = 80.0
BODY_WIDTH = 40.0
BODY_THICKNESS = 8.0
POCKET_DIAMETER = 30.0
POCKET_OFFSET = 0.0
POCKET_DEPTH = 4.0
FILLET_RADIUS = 0.6
BOLT_HOLE_DIA = 5.0
BOLT_HOLE_OFFSET = 20.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 6.0
CLAMP_GAP = 5.0
CHAMFER_DIST = 1.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 4.0
CLEARANCE_WIDTH = 2.0
CLEARANCE_LENGTH = 12.0
CLEARANCE_DEPTH = 4.0

part = s3d.box("Part", BODY_LENGTH, BODY_WIDTH, BODY_THICKNESS)
pocket = s3d.cylinder("Pocket cutter", POCKET_DIAMETER, POCKET_DEPTH)
s3d.cut(part, pocket)
s3d.hole(part, BOLT_HOLE_DIA, on=s3d.grid(2, 2, 2 * BOLT_HOLE_OFFSET, 2 * BOLT_HOLE_OFFSET))
slot_y = BODY_WIDTH / 2 - CLAMP_GAP - SLOT_WIDTH / 2
slot = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, BODY_THICKNESS), y=slot_y)
s3d.cut(part, slot)
rib1_y = -BODY_WIDTH / 2 + CLAMP_GAP + RIB_THICKNESS / 2
rib1 = s3d.at(s3d.box("First rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), y=rib1_y)
s3d.join(part, rib1)
rib1_cutter = s3d.at(s3d.cylinder("First rib cutter", RIB_HEIGHT / 2, RIB_THICKNESS + 1), y=rib1_y)
s3d.cut(part, rib1_cutter)
rib2_y = BODY_WIDTH / 2 - CLAMP_GAP - RIB_THICKNESS / 2
rib2 = s3d.at(s3d.box("Second rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), y=rib2_y)
s3d.join(part, rib2)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(part, boss)
clearance = s3d.box("Clearance cutter", CLEARANCE_LENGTH, CLEARANCE_WIDTH, CLEARANCE_DEPTH)
s3d.cut(part, clearance)