import sand3d as s3d

BASE_RADIUS = 20
TOP_HEX_RADIUS = 30
LOFT_HEIGHT = 50
HEX_SIDES = 6

loft = s3d.loft("Loft",
    s3d.circle(2 * BASE_RADIUS),
    s3d.at(s3d.polygon(HEX_SIDES, TOP_HEX_RADIUS), z=LOFT_HEIGHT))