import sand3d as s3d

CORE_LENGTH = 80.0
CORE_WIDTH = 60.0
CORE_HEIGHT = 15.0
PIN_COUNT = 6
PIN_PATTERN_RADIUS = 20.0
PIN_WIDTH = 8.0
PIN_THICKNESS = 4.0
PIN_HEIGHT = 20.0
PIN_HOLE_DIA = 2.0
PIN_SLOT_WIDTH = 1.0
PIN_SLOT_LEN = 5.0
FILLET_RADIUS = 1.0
BASE_CHAMFER = 0.5

part = s3d.box("Parametric Part", CORE_LENGTH, CORE_WIDTH, CORE_HEIGHT)
s3d.chamfer(part, BASE_CHAMFER, edges="top")
frames = s3d.ring(PIN_COUNT, PIN_PATTERN_RADIUS)
pin = s3d.extrude("pin", s3d.rect(PIN_WIDTH, PIN_THICKNESS), PIN_HEIGHT)
s3d.fillet(pin, FILLET_RADIUS, edges="top")
pins = s3d.at(pin, on=frames)
s3d.join(part, pins)
s3d.hole(part, PIN_HOLE_DIA, depth=PIN_HEIGHT + CORE_HEIGHT * 2, on=frames)
slot = s3d.extrude("slot", s3d.rect(PIN_SLOT_WIDTH, PIN_SLOT_LEN), PIN_THICKNESS)
s3d.cut(part, s3d.at(slot, on=frames, z=PIN_HEIGHT - PIN_THICKNESS))