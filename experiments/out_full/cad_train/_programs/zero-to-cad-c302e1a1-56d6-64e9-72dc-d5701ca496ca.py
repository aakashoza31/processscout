import sand3d as s3d

BORE_DIAMETER = 14.5
COLLAR_THICKNESS = 3.2
OUTER_DIAMETER = 30.0
PIN_HOLE_DIAMETER = 3.0
PIN_HOLE_COUNT = 3
TOP_SLOT_WIDTH = 3.0
TOP_SLOT_LENGTH = 6.0
TOP_SLOT_DEPTH = 0.8
SHOULDER_HEIGHT = 1.0
SHOULDER_EXTENSION = 2.0
BEVEL_SIZE = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = BORE_DIAMETER / 2
pin_radius = (inner_radius + outer_radius) / 2
slot_center_radius = outer_radius - TOP_SLOT_LENGTH / 2 - 1
shoulder_radius = inner_radius + SHOULDER_EXTENSION
cutter_extra_depth = COLLAR_THICKNESS + SHOULDER_HEIGHT + 2
cutter_radius = outer_radius + 1

part = s3d.cylinder("collar", OUTER_DIAMETER, COLLAR_THICKNESS)
s3d.hole(part, BORE_DIAMETER)
s3d.hole(part, PIN_HOLE_DIAMETER, on=s3d.ring(PIN_HOLE_COUNT, pin_radius))
slot = s3d.box("slot cutter", TOP_SLOT_WIDTH, TOP_SLOT_LENGTH, TOP_SLOT_DEPTH)
slots = s3d.at(slot, z=COLLAR_THICKNESS - TOP_SLOT_DEPTH, on=s3d.ring(PIN_HOLE_COUNT, slot_center_radius))
s3d.cut(part, slots)
shoulder = s3d.at(s3d.cylinder("shoulder", shoulder_radius * 2, SHOULDER_HEIGHT), z=-SHOULDER_HEIGHT)
s3d.join(part, shoulder)
triangle = s3d.extrude("edge notch", s3d.polygon(3, BEVEL_SIZE * 2), COLLAR_THICKNESS + 1 - (COLLAR_THICKNESS - BEVEL_SIZE))
triangle = s3d.at(triangle, x=OUTER_DIAMETER / 2, z=COLLAR_THICKNESS - BEVEL_SIZE)
s3d.cut(part, triangle)