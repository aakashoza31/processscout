import sand3d as s3d

HUB_DIAMETER = 30.0
HUB_HEIGHT = 10.0
EXTENSION_LENGTH = 40.0
EXTENSION_WIDTH = 15.0
KNURL_PITCH = 2.0
KNURL_DEPTH = 0.5
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 30.0
CHAMFER_SIZE = 0.8

arm_offset = HUB_DIAMETER / 2 + EXTENSION_LENGTH / 2
slot_width = HUB_DIAMETER / 2
slot_height = HUB_DIAMETER / 8
knurl_width = KNURL_PITCH * 0.8

part = s3d.box("Part", HUB_DIAMETER, HUB_DIAMETER, HUB_HEIGHT)
arms_y = s3d.at(s3d.box("ArmY", EXTENSION_WIDTH, EXTENSION_LENGTH, HUB_HEIGHT), on=s3d.grid(1, 2, 0, 2 * arm_offset))
arms_x = s3d.at(s3d.box("ArmX", EXTENSION_LENGTH, EXTENSION_WIDTH, HUB_HEIGHT), on=s3d.grid(2, 1, 2 * arm_offset, 0))
s3d.join(part, arms_y, arms_x)
slot = s3d.at(s3d.extrude("Slot", s3d.rect(slot_width, slot_height), HUB_HEIGHT + 1), z=-0.5)
s3d.cut(part, slot)
s3d.chamfer(part, CHAMFER_SIZE, edges="side")
s3d.pocket(part, s3d.rect(knurl_width, KNURL_DEPTH), depth=KNURL_DEPTH, on=s3d.grid(14, 14, KNURL_PITCH, KNURL_PITCH).move(z=HUB_HEIGHT))
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(4, arm_offset, start=0))