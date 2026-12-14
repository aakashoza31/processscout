import sand3d as s3d

BASE_RADIUS = 40
TOP_MAJOR_RADIUS = 60
TOP_MINOR_RADIUS = 30
LOFT_HEIGHT = 250

loft = s3d.loft("Loft",
    s3d.at(s3d.ellipse(2 * BASE_RADIUS, 2 * BASE_RADIUS), z=0),
    s3d.at(s3d.ellipse(86.25, 76.875), z=LOFT_HEIGHT / 4),
    s3d.at(s3d.ellipse(100, 70), z=LOFT_HEIGHT / 2),
    s3d.at(s3d.ellipse(113.75, 63.125), z=3 * LOFT_HEIGHT / 4),
    s3d.at(s3d.ellipse(2 * TOP_MAJOR_RADIUS, 2 * TOP_MINOR_RADIUS), z=LOFT_HEIGHT))