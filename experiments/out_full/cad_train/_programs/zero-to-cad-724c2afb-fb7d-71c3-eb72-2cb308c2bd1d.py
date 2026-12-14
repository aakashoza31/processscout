import sand3d as s3d
OUTER_DIAMETER = 30.0
COLLAR_WIDTH = 12.0
BORE_DIAMETER = 10.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 4.0
CHAMFER_SIZE = 0.7
SET_SCREW_DIAMETER = 3.0
SET_SCREW_ANGLE = 45.0
RELIEF_RADIUS = 2.0
collar = s3d.cylinder("Collar", OUTER_DIAMETER, COLLAR_WIDTH)
s3d.hole(collar, BORE_DIAMETER)
s3d.chamfer(collar, CHAMFER_SIZE, edges="top", angle=30)
keyway = s3d.at(s3d.box("keyway", KEYWAY_DEPTH, KEYWAY_WIDTH, COLLAR_WIDTH + 2.0), x=OUTER_DIAMETER / 2 - KEYWAY_DEPTH / 2)
screw_length = OUTER_DIAMETER / 2 + 2.0
screw = s3d.at(s3d.cylinder("screw cutter", SET_SCREW_DIAMETER, screw_length), x=OUTER_DIAMETER / 2 - KEYWAY_DEPTH / 2, z=-screw_length / 2, ry=90, rz=SET_SCREW_ANGLE)
relief = s3d.at(s3d.box("relief cutter", RELIEF_RADIUS * 2, RELIEF_RADIUS, COLLAR_WIDTH + 2.0), x=BORE_DIAMETER / 2 + RELIEF_RADIUS)
s3d.cut(collar, keyway, screw, relief)