import sand3d as s3d
import math

HEX_HALF_HEIGHT = 60
HEX_INNER_X = HEX_HALF_HEIGHT / math.sqrt(3)
HEX_OUTER_X = 2 * HEX_INNER_X
BASE_DEPTH = 40
POST_RADIUS = 25
POST_HEIGHT = 150
HEX_SIDE_COUNT = 6

base = s3d.extrude("HexagonalBase", s3d.polygon(HEX_SIDE_COUNT, 2 * HEX_OUTER_X), BASE_DEPTH)
# The source hex has vertices at (±hex_outer_x, 0) and (±hex_inner_x, ±60),
# i.e. a regular hex with its corner on X.
post = s3d.at(s3d.cylinder("CylindricalPost", 2 * POST_RADIUS, POST_HEIGHT), z=BASE_DEPTH)
s3d.join(base, post)