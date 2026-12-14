import sand3d as s3d
DIAMETER = 12.7
SHAFT_LENGTH = 431.8
NOTCH_LENGTH = 12.7
NOTCH_DEPTH = 25.4
NOTCH_HEIGHT = DIAMETER
shaft = s3d.at(s3d.cylinder("Shaft", DIAMETER, SHAFT_LENGTH), x=-SHAFT_LENGTH / 2, z=DIAMETER / 2, ry=90)
cutter = s3d.at(s3d.box("NotchCutter", NOTCH_LENGTH, NOTCH_DEPTH, NOTCH_HEIGHT), z=DIAMETER / 2)
s3d.cut(shaft, cutter)