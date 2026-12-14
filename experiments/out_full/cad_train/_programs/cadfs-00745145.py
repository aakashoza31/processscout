import sand3d as s3d
import math
OUTER_RADIUS = 15.08
BODY_LENGTH = 25.0
HOLE_DIAMETER = 5.1054
COUNTERSINK_DIAMETER = 13.4874
COUNTERSINK_ANGLE = 82.0
body = s3d.cylinder("Part", OUTER_RADIUS * 2, BODY_LENGTH)
body = s3d.at(body, ry=90, x=-BODY_LENGTH / 2, y=0, z=OUTER_RADIUS - 0.2256)
end_frame = s3d.Frame((BODY_LENGTH / 2, 0, OUTER_RADIUS - 0.2256), normal=(1, 0, 0))
s3d.hole(body, HOLE_DIAMETER, on=end_frame, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))