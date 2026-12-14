import sand3d as s3d

EXTRUSION_DEPTH = 25.4
LARGE_RADIUS = 52.71
SMALL_RADIUS = 36.97
LARGE_X = 0.0
LARGE_Y = -0.20
SMALL_X = -15.54
SMALL_Y = 15.91

large = s3d.at(s3d.cylinder("large lobe", LARGE_RADIUS * 2, EXTRUSION_DEPTH), x=LARGE_X, y=LARGE_Y)
small = s3d.at(s3d.cylinder("small lobe", SMALL_RADIUS * 2, EXTRUSION_DEPTH), x=SMALL_X, y=SMALL_Y)
s3d.join(large, small)