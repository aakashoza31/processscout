import sand3d as s3d

PLATE_WIDTH = 430.53
PLATE_HEIGHT = 425.45
PLATE_DEPTH = 17.78
NOTCH_WIDTH = 9.525
NOTCH_DEPTH = 25.4
NOTCH_HEIGHT = 8.255

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
notches = s3d.at(s3d.box("Notch cutter", NOTCH_WIDTH, NOTCH_DEPTH, NOTCH_HEIGHT), on=[s3d.Frame((-210.5025, -200.025, 0)), s3d.Frame((210.5025, -200.025, 0))])
s3d.cut(plate, notches)