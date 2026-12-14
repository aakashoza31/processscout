import sand3d as s3d

LENGTH = 1409.446
HALF_WIDTH = 50.8
HALF_HEIGHT = 25.4
CORNER_RADIUS = 3.175
END_CUT_LENGTH = 35.57

profile = s3d.poly([
    (END_CUT_LENGTH, -HALF_HEIGHT),
    (LENGTH - END_CUT_LENGTH, -HALF_HEIGHT),
    (LENGTH, HALF_HEIGHT),
    (0, HALF_HEIGHT),
])
bar = s3d.extrude("ParametricBar", profile, 2 * HALF_WIDTH)
bar = s3d.at(bar, rx=90, x=-LENGTH / 2, y=HALF_WIDTH, z=HALF_HEIGHT)
