import sand3d as s3d
OUTER_RADIUS = 139.7
NOTCH_RADIUS = 63.5
THICKNESS = 25.4
HOLE_DIAMETER = 12.7
HOLE_DEPTH = 127.0

part = s3d.cylinder("Part", 2 * OUTER_RADIUS, THICKNESS)
s3d.hole(part, HOLE_DIAMETER)
notch = s3d.cylinder("notch", 2 * NOTCH_RADIUS, THICKNESS)
s3d.cut(part, s3d.at(notch, on=s3d.ring(6, OUTER_RADIUS)))