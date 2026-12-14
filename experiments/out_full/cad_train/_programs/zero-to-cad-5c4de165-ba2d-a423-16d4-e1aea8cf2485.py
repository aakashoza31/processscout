import sand3d as s3d
import math

CIRCLE_R = 10
HEX_SIDE = 12
LOFT_HEIGHT = 80
HEX_RADIUS = HEX_SIDE / 2
POLYGON_SIDES = 6

loft = s3d.loft("loft",
    s3d.at(s3d.circle(CIRCLE_R * 2), z=0),
    s3d.at(s3d.polygon(POLYGON_SIDES, HEX_RADIUS * 2), z=LOFT_HEIGHT))