import sand3d as s3d

OUTER_RADIUS = 7.5057
BORE_RADIUS = 2.9972
BODY_LENGTH = 21.9964
CROSS_HOLE_RADIUS = 1.4986
CROSS_HOLE_OFFSET = 8.2042

body = s3d.tube("Body", 2 * OUTER_RADIUS, 2 * BORE_RADIUS, BODY_LENGTH)
body = s3d.at(body, rx=90, y=BODY_LENGTH / 2, z=OUTER_RADIUS)
cross_holes = s3d.at(s3d.cylinder("CrossHole", 2 * CROSS_HOLE_RADIUS, 2 * OUTER_RADIUS), on=[s3d.Frame((0, -CROSS_HOLE_OFFSET, 0)), s3d.Frame((0, CROSS_HOLE_OFFSET, 0))])
s3d.cut(body, cross_holes)