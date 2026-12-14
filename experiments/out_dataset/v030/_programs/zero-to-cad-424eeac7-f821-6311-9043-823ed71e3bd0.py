import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_TOTAL_HEIGHT = 20.0
SHAFT_RADIUS = 8.0
SHAFT_EXTENSION_HEIGHT = 12.0
KEY_SLOT_WIDTH = 8.0
KEY_SLOT_LENGTH = 24.0
KEY_SLOT_DEPTH = 5.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 6.0
RIB_COUNT = 8
CHAMFER_DISTANCE = 0.8

DISK_HEIGHT = KNOB_TOTAL_HEIGHT - SHAFT_EXTENSION_HEIGHT

part = s3d.cylinder("Knob", 2 * KNOB_OUTER_RADIUS, DISK_HEIGHT)
boss = s3d.at(s3d.cylinder("shaft", 2 * SHAFT_RADIUS, KNOB_TOTAL_HEIGHT))
s3d.join(part, boss)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, KNOB_TOTAL_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, KNOB_OUTER_RADIUS - RIB_WIDTH / 2))
s3d.join(part, ribs)
slot = s3d.box("key slot cutter", KEY_SLOT_LENGTH, KEY_SLOT_WIDTH, KEY_SLOT_DEPTH)
slot = s3d.at(slot, x=KNOB_OUTER_RADIUS / 2, z=KNOB_TOTAL_HEIGHT - KEY_SLOT_DEPTH)
s3d.cut(part, slot)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top")