import sand3d as s3d

DISC_DIAMETER = 80
DISC_THICKNESS = 5
BOSS_DIAMETER = 20
BOSS_HEIGHT = 4
OUTER_CHAMFER = 1
SLOT_WIDTH = 8
SLOT_LENGTH = 40
MOUNTING_HOLE_DIA = 4
MOUNTING_HOLE_OFFSET = 30
MOUNTING_HOLE_DEPTH = 5
RIB_WIDTH = 6
RIB_HEIGHT = 2
RIB_OFFSET = 12
SLOT_EXTRA_DEPTH = 0.2
BOOLEAN_OVERLAP = 0.1
CUTTER_EXTRA_DEPTH = 2 * BOOLEAN_OVERLAP

part = s3d.cylinder("disc", DISC_DIAMETER, DISC_THICKNESS)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(part, boss)
rib_center = BOSS_DIAMETER / 2 + RIB_OFFSET
rib_frames = [s3d.Frame((rib_center, 0, 0)), s3d.Frame((-rib_center, 0, 0)), s3d.Frame((0, rib_center, 0)), s3d.Frame((0, -rib_center, 0))]
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, DISC_THICKNESS), on=rib_frames)
s3d.join(part, ribs)
slot_depth = DISC_THICKNESS + SLOT_EXTRA_DEPTH
slot = s3d.at(s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, slot_depth), z=-BOOLEAN_OVERLAP)
s3d.cut(part, slot)
s3d.chamfer(part, OUTER_CHAMFER)