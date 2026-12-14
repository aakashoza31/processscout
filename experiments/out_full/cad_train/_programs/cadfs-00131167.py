import sand3d as s3d

FLANGE_RADIUS = 8.0
FLANGE_DEPTH = 6.0
SHAFT_RADIUS = 5.5
SHAFT_LENGTH = 22.0
COLLAR_RADIUS = 6.5
COLLAR_DEPTH = 10.0
COLLAR_CHAMFER = 1.0
HEX_RADIUS = 3.46
HEX_DEPTH = 2.0
REAR_PIN_RADIUS = 2.0
REAR_PIN_LENGTH = 1.0
SLOT_WIDTH = 1.0
SLOT_INNER_RADIUS = 5.7
SLOT_OUTER_RADIUS = 7.7
SLOT_DEPTH = 20.0
SEGMENTS = 96

BASE_Z = FLANGE_DEPTH + HEX_DEPTH + REAR_PIN_LENGTH
flange = s3d.at(s3d.cylinder("Flange", FLANGE_RADIUS * 2, FLANGE_DEPTH), z=-FLANGE_DEPTH + BASE_Z)
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH), z=BASE_Z)
collar = s3d.at(s3d.cylinder("Collar", COLLAR_RADIUS * 2, COLLAR_DEPTH), z=SHAFT_LENGTH - COLLAR_DEPTH + BASE_Z)
hex_part = s3d.at(s3d.extrude("Hex", s3d.polygon(6, HEX_RADIUS * 2), HEX_DEPTH), z=-FLANGE_DEPTH - HEX_DEPTH + BASE_Z)
pin = s3d.at(s3d.cylinder("RearPin", REAR_PIN_RADIUS * 2, REAR_PIN_LENGTH), z=-FLANGE_DEPTH - HEX_DEPTH - REAR_PIN_LENGTH + BASE_Z)
shaft = s3d.join(shaft, flange, collar, hex_part, pin)
slot_height = SLOT_OUTER_RADIUS - SLOT_INNER_RADIUS
slot = s3d.at(s3d.box("LongitudinalSlot", SLOT_WIDTH, slot_height, SLOT_DEPTH), y=(SLOT_INNER_RADIUS + SLOT_OUTER_RADIUS) / 2, z=SHAFT_LENGTH - SLOT_DEPTH + BASE_Z)
s3d.cut(shaft, slot)