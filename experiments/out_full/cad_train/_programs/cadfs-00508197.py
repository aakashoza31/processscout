import sand3d as s3d

SHAFT_RADIUS = 4.25
INTERMEDIATE_RADIUS = 6.65
HEAD_RADIUS = 11.0
SHAFT_DEPTH = 442.0
INTERMEDIATE_DEPTH = 21.5
HEAD_DEPTH = 28.7
OFFSET = 25.0
SLOT_X_START = 16.4
SLOT_X_END = 26.9
SLOT_HALF_WIDTH = 7.15
SLOT_DEPTH = 3.4
SLOT_THROUGH_DEPTH = 25.0

X_SHIFT = (SHAFT_DEPTH - OFFSET - (OFFSET + HEAD_DEPTH)) / 2
Z_SHIFT = HEAD_RADIUS

def axial_cylinder(name, radius, depth, x):
    return s3d.at(s3d.cylinder(name, 2 * radius, depth), x=x, z=Z_SHIFT, ry=90)

shaft = axial_cylinder("Shaft", SHAFT_RADIUS, SHAFT_DEPTH, OFFSET - SHAFT_DEPTH + X_SHIFT)
intermediate = axial_cylinder("Intermediate", INTERMEDIATE_RADIUS, INTERMEDIATE_DEPTH, OFFSET + X_SHIFT)
head = axial_cylinder("Head", HEAD_RADIUS, HEAD_DEPTH, OFFSET + X_SHIFT)
s3d.join(shaft, intermediate, head)
slot = s3d.at(s3d.box("Slot cutter", SLOT_X_END - SLOT_X_START, 2 * SLOT_HALF_WIDTH, SLOT_THROUGH_DEPTH + SLOT_DEPTH), x=(SLOT_X_START + SLOT_X_END) / 2 + X_SHIFT, z=Z_SHIFT - SLOT_DEPTH)
s3d.cut(shaft, slot)