import sand3d as s3d

RADIUS = 4.0
LENGTH = 86.0
END_CHAMFER = 0.5
SLOT_HALF_WIDTH = 1.0
SLOT_BOTTOM = 2.67
SLOT_TOP = 5.35
SLOT_DEPTH = 25.0
SIDE_SLOT_START = 58.0
SIDE_SLOT_END = 68.0
SIDE_SLOT_LOW = -7.44
SIDE_SLOT_HIGH = 8.64
SIDE_SLOT_DEPTH = 25.0

part = s3d.at(s3d.cylinder("ParametricPart", 2 * RADIUS, LENGTH), ry=90, x=-LENGTH / 2, z=RADIUS)
s3d.chamfer(part, END_CHAMFER, angle=20)
end_recess = s3d.at(s3d.box("End recess", SLOT_DEPTH, 2 * SLOT_HALF_WIDTH, SLOT_TOP - SLOT_BOTTOM), x=LENGTH / 2 - SLOT_DEPTH / 2, z=SLOT_BOTTOM + RADIUS)
s3d.cut(part, end_recess)
side_recess = s3d.at(s3d.box("Side recess", SIDE_SLOT_END - SIDE_SLOT_START, SIDE_SLOT_HIGH - SIDE_SLOT_LOW, SIDE_SLOT_DEPTH), x=(SIDE_SLOT_START + SIDE_SLOT_END) / 2 - LENGTH / 2, z=RADIUS - SIDE_SLOT_DEPTH / 2 + RADIUS)
s3d.cut(part, side_recess)