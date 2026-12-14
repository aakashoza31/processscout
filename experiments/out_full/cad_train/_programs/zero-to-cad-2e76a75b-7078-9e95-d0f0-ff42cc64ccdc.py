import sand3d as s3d

LEVER_LENGTH = 80
LEVER_HEIGHT = 30
THICKNESS = 5
TAB_WIDTH = 20
TAB_HEIGHT = 10
SLOT_WIDTH = 5
SLOT_LENGTH = 25
BASE_FILLET_RADIUS = 3
EDGE_CHAMFER = 0.5

shoulder_x = LEVER_LENGTH - TAB_WIDTH
shoulder_z = LEVER_HEIGHT - TAB_HEIGHT
slot_center_x = LEVER_LENGTH / 2 - LEVER_LENGTH / 2
slot_center_z = shoulder_z / 2
profile = s3d.poly([(-LEVER_LENGTH / 2, 0), (LEVER_LENGTH / 2, 0), (LEVER_LENGTH / 2, LEVER_HEIGHT), (shoulder_x - LEVER_LENGTH / 2, LEVER_HEIGHT), (shoulder_x - LEVER_LENGTH / 2, shoulder_z), (-LEVER_LENGTH / 2, shoulder_z)])
lever = s3d.extrude("Lever", profile, THICKNESS)
lever = s3d.at(lever, rx=90, y=-THICKNESS / 2)
slot = s3d.box("Slot", SLOT_LENGTH, THICKNESS + 2, SLOT_WIDTH)
slot = s3d.at(slot, x=slot_center_x, y=-THICKNESS / 2, z=slot_center_z, rx=90)
lever = s3d.cut(lever, slot)
