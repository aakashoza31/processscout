import sand3d as s3d

OUTER_DIAMETER = 88.0
THICKNESS = 15.0
BORE_DIAMETER = 10.0
KEYWAY_WIDTH = 5.0
KEYWAY_DEPTH = 3.0

gear = s3d.cylinder("Gear", OUTER_DIAMETER, THICKNESS)
s3d.hole(gear, BORE_DIAMETER)
keyway = s3d.box("keyway cutter", KEYWAY_WIDTH, KEYWAY_DEPTH, THICKNESS + 2.0)
keyway = s3d.at(keyway, y=BORE_DIAMETER / 2.0 - KEYWAY_DEPTH / 2.0, z=-1.0)
s3d.cut(gear, keyway)