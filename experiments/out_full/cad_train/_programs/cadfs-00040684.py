import sand3d as s3d
OUTER_RADIUS = 4.0
AXIAL_BORE_RADIUS = 1.0
BODY_LENGTH = 10.0
SIDE_HOLE_RADIUS = 1.41
SIDE_HOLE_POSITION = -7.0
SIDE_HOLE_DEPTH = 5.0
body = s3d.cylinder("Body", OUTER_RADIUS * 2, BODY_LENGTH)
body = s3d.at(body, ry=90, x=-BODY_LENGTH / 2, z=OUTER_RADIUS)
s3d.hole(body, AXIAL_BORE_RADIUS * 2, on=s3d.Frame(origin=(-BODY_LENGTH / 2, 0, OUTER_RADIUS), normal=(-1, 0, 0)))
cutter = s3d.cylinder("side cutter", SIDE_HOLE_RADIUS * 2, SIDE_HOLE_DEPTH)
cutter = s3d.at(cutter, rx=90, x=SIDE_HOLE_POSITION + BODY_LENGTH / 2, y=-OUTER_RADIUS + SIDE_HOLE_DEPTH / 2, z=OUTER_RADIUS)
s3d.cut(body, cutter)