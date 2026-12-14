import sand3d as s3d

WIDTH = 70.0
HEIGHT = 100.0
THICKNESS = 7.0
CORNER_RADIUS = 2.0
NOTCH_WIDTH = 61.95 - 17.94
NOTCH_DEPTH = 10.0 + 100.0 - 105.29
NOTCH_CUT_DEPTH = 3.0
plate = s3d.extrude("RoundedPlate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
notch = s3d.at(s3d.box("NotchCutter", NOTCH_WIDTH, NOTCH_DEPTH + 1.0, NOTCH_CUT_DEPTH + 2.0), y=HEIGHT / 2 - NOTCH_DEPTH / 2 + 0.5, z=THICKNESS - NOTCH_CUT_DEPTH - 1.0)
s3d.cut(plate, notch)