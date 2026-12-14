import sand3d as s3d
import math

BODY_RADIUS = 5.0
BODY_HEIGHT = 18.0
CHAMFER_WIDTH = 1.0
TOP_HEIGHT = 3.0
TOP_HALF_WIDTH = 7.0
TOP_X = TOP_HALF_WIDTH / math.sqrt(3.0)
TOP_LONG_X = 2.0 * TOP_X

body = s3d.revolve("body", [(0, 0), (BODY_RADIUS - CHAMFER_WIDTH, 0), (BODY_RADIUS, CHAMFER_WIDTH), (BODY_RADIUS, BODY_HEIGHT), (0, BODY_HEIGHT)])
top = s3d.extrude("top", s3d.poly([(TOP_X, TOP_HALF_WIDTH), (TOP_LONG_X, 0), (TOP_X, -TOP_HALF_WIDTH), (-TOP_X, -TOP_HALF_WIDTH), (-TOP_LONG_X, 0), (-TOP_X, TOP_HALF_WIDTH)]), TOP_HEIGHT)
top = s3d.at(top, z=BODY_HEIGHT - 0.1)
s3d.join(body, top)