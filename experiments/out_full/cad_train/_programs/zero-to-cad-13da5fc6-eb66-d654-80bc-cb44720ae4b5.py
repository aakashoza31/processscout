import sand3d as s3d

KNOB_OUTER_RADIUS = 25.0
KNOB_TOTAL_HEIGHT = 15.0
SHAFT_RADIUS = 7.0
SHAFT_SECTION_HEIGHT = 5.0
MAGNET_POCKET_RADIUS = 4.0
MAGNET_POCKET_DEPTH = 2.0
CHAMFER_SIZE = 0.8
GRIP_SLOT_WIDTH = 2.0
GRIP_SLOT_LENGTH = 8.0
GRIP_SLOT_DEPTH = 4.0
GRIP_SLOT_COUNT = 6
MOUNT_HOLE_RADIUS = 1.5
MOUNT_HOLE_OFFSET_RADIUS = 18.0

base_height = KNOB_TOTAL_HEIGHT - SHAFT_SECTION_HEIGHT
slot_height = KNOB_TOTAL_HEIGHT - SHAFT_SECTION_HEIGHT / 2
slot_radius = KNOB_OUTER_RADIUS - GRIP_SLOT_DEPTH / 2
body = s3d.cylinder("Knob", 2 * KNOB_OUTER_RADIUS, base_height)
shaft = s3d.at(s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_SECTION_HEIGHT), z=base_height)
s3d.join(body, shaft)
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=45)
s3d.hole(body, 2 * MAGNET_POCKET_RADIUS, depth=MAGNET_POCKET_DEPTH, on=s3d.Frame((0, 0, KNOB_TOTAL_HEIGHT)).turn())
slot = s3d.at(s3d.box("Grip slot", GRIP_SLOT_WIDTH, GRIP_SLOT_LENGTH, GRIP_SLOT_DEPTH), z=slot_height-GRIP_SLOT_DEPTH)
slots = s3d.at(slot, on=s3d.ring(GRIP_SLOT_COUNT, slot_radius))
s3d.cut(body, slots)
s3d.hole(body, 2 * MOUNT_HOLE_RADIUS, on=s3d.ring(4, MOUNT_HOLE_OFFSET_RADIUS))