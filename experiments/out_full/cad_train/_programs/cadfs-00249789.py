import sand3d as s3d

LENGTH = 600.0
BASE_WIDTH = 200.0
UPPER_WIDTH = 150.0
BASE_DEPTH = 5.0
UPPER_DEPTH = 45.0

profile = s3d.poly([(0, -BASE_WIDTH / 2), (0, BASE_WIDTH / 2), (BASE_DEPTH, BASE_WIDTH / 2), (BASE_DEPTH, UPPER_WIDTH / 2), (BASE_DEPTH + UPPER_DEPTH, UPPER_WIDTH / 2), (BASE_DEPTH + UPPER_DEPTH, -UPPER_WIDTH / 2), (BASE_DEPTH, -UPPER_WIDTH / 2), (BASE_DEPTH, -BASE_WIDTH / 2)])
solid = s3d.extrude("SteppedSolid", profile, LENGTH, both=True)
s3d.transform(solid, ry=-90)