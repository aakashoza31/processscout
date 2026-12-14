import sand3d as s3d
OVERALL_LENGTH = 114.3
RADIUS = 5.08
SLOT_LENGTH = 10.16
SLOT_HALF_HEIGHT = 2.54
SLOT_DEPTH = 25.4
body = s3d.at(s3d.cylinder("RevolvedBody", 2 * RADIUS, OVERALL_LENGTH), x=-OVERALL_LENGTH / 2, z=RADIUS, ry=90)
cutter = s3d.at(s3d.box("SlotCutter", SLOT_LENGTH, 2 * SLOT_HALF_HEIGHT, SLOT_DEPTH), z=RADIUS)
s3d.cut(body, cutter)