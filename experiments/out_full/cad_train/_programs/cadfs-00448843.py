import sand3d as s3d
import math

BASE_RADIUS = 10.5
BASE_DEPTH = 4.0
COLUMN_RADIUS = 8.0
COLUMN_DEPTH = 39.0
POST_APOTHEM = 0.866
POST_RADIUS = POST_APOTHEM / math.cos(math.pi / 6.0)
POST_DEPTH = 5.0
POST_ANGLE = 0.00915
CIRCLE_SEGMENTS = 96
HEXAGON_SIDES = 6

base = s3d.cylinder("base flange", 2 * BASE_RADIUS, BASE_DEPTH)
column = s3d.at(s3d.cylinder("column", 2 * COLUMN_RADIUS, COLUMN_DEPTH), z=BASE_DEPTH)
post_profile = s3d.polygon(HEXAGON_SIDES, 2 * POST_RADIUS)
post = s3d.at(s3d.extrude("top post", post_profile, POST_DEPTH), z=BASE_DEPTH + COLUMN_DEPTH, rz=POST_ANGLE * 180 / math.pi)
s3d.join(base, column, post)