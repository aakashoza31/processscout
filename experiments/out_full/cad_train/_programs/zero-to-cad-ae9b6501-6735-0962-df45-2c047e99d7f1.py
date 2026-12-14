import sand3d as s3d

LENGTH = 80
DEPTH = 15
HEIGHT = 12
NOTCH_WIDTH = 4
NOTCH_DEPTH = 4
NOTCH_COUNT = 9

rail = s3d.box("rail", LENGTH, DEPTH, HEIGHT)
notch = s3d.box("notch", NOTCH_WIDTH, NOTCH_DEPTH, HEIGHT)
notches = s3d.at(notch, on=s3d.grid(NOTCH_COUNT, 1, 8).move(y=-DEPTH / 2 + NOTCH_DEPTH / 2))
s3d.cut(rail, notches)