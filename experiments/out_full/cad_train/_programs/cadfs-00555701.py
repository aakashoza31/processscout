import sand3d as s3d

LARGE_RADIUS = 3.5
SMALL_RADIUS = 0.35
CYLINDER_LENGTH = 190
LOFT_LENGTH = 10

rod = s3d.cylinder("ParametricRod", LARGE_RADIUS * 2, CYLINDER_LENGTH)
tip = s3d.at(s3d.cone("tip", LARGE_RADIUS * 2, LOFT_LENGTH, d2=SMALL_RADIUS * 2), z=CYLINDER_LENGTH)
s3d.join(rod, tip)