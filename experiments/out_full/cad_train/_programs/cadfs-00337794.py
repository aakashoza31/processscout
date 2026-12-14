import sand3d as s3d
import math

CENTER_DISTANCE = 85.0
OUTER_RADIUS = 12.5
HOLE_RADIUS = 6.0
WEB_HALF_WIDTH = 8.0
THICKNESS = 25.0

TANGENT_OFFSET = math.sqrt(OUTER_RADIUS ** 2 - WEB_HALF_WIDTH ** 2)
WEB_LENGTH = CENTER_DISTANCE - 2 * TANGENT_OFFSET

left_end = s3d.at(s3d.cylinder("left end", 2 * OUTER_RADIUS, THICKNESS), x=-CENTER_DISTANCE / 2)
right_end = s3d.at(s3d.cylinder("right end", 2 * OUTER_RADIUS, THICKNESS), x=CENTER_DISTANCE / 2)
web = s3d.box("web", WEB_LENGTH, 2 * WEB_HALF_WIDTH, THICKNESS)
part = s3d.join(left_end, right_end, web)
s3d.hole(part, 2 * HOLE_RADIUS, on=s3d.ring(2, CENTER_DISTANCE / 2))