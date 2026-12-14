import sand3d as s3d

BOTTOM_RADIUS = 5
TOP_RADIUS = 17.32
HEIGHT = 25
SIDES = 6

solid = s3d.loft("Loft",
    s3d.at(s3d.circle(2 * BOTTOM_RADIUS), z=0),
    s3d.at(s3d.polygon(SIDES, 2 * TOP_RADIUS), z=HEIGHT, rz=30),
)