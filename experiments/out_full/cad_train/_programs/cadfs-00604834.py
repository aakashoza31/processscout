import sand3d as s3d

HALF_WIDTH = 35
HALF_LENGTH = 60
THICKNESS = 25
NOTCH_RADIUS = 8

part = s3d.box("Part", 2 * HALF_WIDTH, 2 * HALF_LENGTH, THICKNESS)
cutter = s3d.at(s3d.cylinder("End cut", 2 * NOTCH_RADIUS, 2 * HALF_WIDTH + 2), x=0, y=-HALF_LENGTH, z=THICKNESS, ry=90)
s3d.cut(part, cutter)