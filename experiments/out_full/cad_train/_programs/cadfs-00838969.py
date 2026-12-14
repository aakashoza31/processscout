import sand3d as s3d
OUTER_RADIUS = 57.15
INNER_RADIUS = 50.8
TUBE_HEIGHT = 177.8
BASE_HEIGHT = 25.4
HOLE_RADIUS = 38.1
HOLE_HEIGHTS = (50.8, 127.0)
CUTTER_OUTER_RADIUS = OUTER_RADIUS + 25.4
CUTTER_INNER_RADIUS = INNER_RADIUS - 2.0
body = s3d.at(s3d.tube("Hollow cylindrical body", OUTER_RADIUS * 2, INNER_RADIUS * 2, TUBE_HEIGHT), z=BASE_HEIGHT)
cutter_depth = CUTTER_OUTER_RADIUS - CUTTER_INNER_RADIUS
cutter_center = (CUTTER_OUTER_RADIUS + CUTTER_INNER_RADIUS) / 2
cutter = s3d.cylinder("Side opening cutter", HOLE_RADIUS * 2, cutter_depth)
cutter = s3d.at(cutter, z=HOLE_HEIGHTS[0], rx=90, x=cutter_center)
s3d.cut(body, cutter)
cutter = s3d.cylinder("Side opening cutter", HOLE_RADIUS * 2, cutter_depth)
cutter = s3d.at(cutter, z=HOLE_HEIGHTS[1], rx=90, x=cutter_center)
cutter = s3d.at(cutter, rz=45)
s3d.cut(body, cutter)