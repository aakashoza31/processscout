import sand3d as s3d

FOOT_RADIUS = 40.0
LOFT_HEIGHT = 80.0
DOME_MAJOR = 60.0
DOME_MINOR = 40.0

loft = s3d.loft("Loft", s3d.polygon(5, FOOT_RADIUS), s3d.at(s3d.ellipse(DOME_MAJOR, DOME_MINOR), z=LOFT_HEIGHT))