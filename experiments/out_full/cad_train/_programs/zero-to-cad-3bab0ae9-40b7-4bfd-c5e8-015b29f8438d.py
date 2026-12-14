import sand3d as s3d

COLLAR_LENGTH = 30.0
INNER_DIAMETER = 5.0
OUTER_DIAMETER = 20.0
KEYWAY_WIDTH = 1.0
KEYWAY_CHAMFER = 0.3
MOUNT_HOLE_DIAMETER = 3.0
RELIEF_WIDTH = 4.0
RELIEF_DEPTH = 2.0
RELIEF_HEIGHT = 3.0

collar = s3d.extrude("collar", s3d.circle(OUTER_DIAMETER), COLLAR_LENGTH)
s3d.hole(collar, INNER_DIAMETER)
keyway = s3d.box("keyway cutter", KEYWAY_WIDTH, (OUTER_DIAMETER - INNER_DIAMETER) / 2 + 0.2, COLLAR_LENGTH + COLLAR_LENGTH / 10)
s3d.at(keyway, x=INNER_DIAMETER / 2 + (OUTER_DIAMETER - INNER_DIAMETER) / 4)
s3d.cut(collar, keyway)
s3d.chamfer(collar, KEYWAY_CHAMFER, angle=30)
s3d.hole(collar, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, OUTER_DIAMETER - 1))
relief = s3d.box("relief cutter", RELIEF_WIDTH, RELIEF_DEPTH, RELIEF_HEIGHT)
s3d.at(relief, x=-OUTER_DIAMETER / 2 + RELIEF_DEPTH / 2)
s3d.cut(collar, relief)
