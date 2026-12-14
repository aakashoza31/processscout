import sand3d as s3d

OUTER_DIAMETER = 22.225
BODY_LENGTH = 82.55
BORE_DIAMETER = 12.7
CROSS_HOLE_DIAMETER = 3.556
CROSS_HOLE_DEPTH = 22.225

body = s3d.cylinder("Part", OUTER_DIAMETER, BODY_LENGTH)
s3d.hole(body, BORE_DIAMETER)
s3d.hole(body, CROSS_HOLE_DIAMETER, depth=CROSS_HOLE_DEPTH, on=[s3d.Frame((0, 0, 10.922), normal=(1, 0, 0)), s3d.Frame((0, 0, -13.97), normal=(1, 0, 0))])