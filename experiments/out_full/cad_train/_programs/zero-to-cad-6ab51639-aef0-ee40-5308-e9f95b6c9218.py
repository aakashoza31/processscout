import sand3d as s3d

LEVER_LENGTH = 80
LEVER_WIDTH = 20
LEVER_THICKNESS = 15
BOSS_DIAMETER = 30
SLOT_WIDTH = 6
SLOT_LENGTH = 25
PIN_HOLE_DIAMETER = 4
MOUNT_HOLE_DIAMETER = 5
CHAMFER_DISTANCE = 1
FILLET_DISTANCE = 2
RIB_WIDTH = 6
RIB_HEIGHT = 2
RIB_SPACING = 12

boss_center_x = -LEVER_LENGTH / 2 + BOSS_DIAMETER / 2
mount_offset_x = LEVER_LENGTH / 2 - 10
base = s3d.box("base", LEVER_LENGTH, LEVER_WIDTH, LEVER_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, LEVER_THICKNESS), x=boss_center_x)
s3d.fillet(boss, FILLET_DISTANCE, edges="top bottom")
s3d.join(base, boss)
slot = s3d.at(s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), LEVER_THICKNESS + 2), x=boss_center_x, z=-1)
s3d.cut(base, slot)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(mount_offset_x, LEVER_WIDTH / 4), (mount_offset_x, -LEVER_WIDTH / 4)])