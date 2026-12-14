import sand3d as s3d
LENGTH = 711.2
WIDTH = 457.2
THICKNESS = 12.7
OFFSET = 25.4
NOTCH_WIDTH = 165.1
NOTCH_DEPTH = 177.8
NOTCH_X = 273.05
NOTCH_Y = 177.8
plate = s3d.extrude("plate", s3d.rect(LENGTH, WIDTH), THICKNESS)
s3d.cut(plate,
    s3d.at(s3d.box("notch lower", NOTCH_WIDTH, NOTCH_DEPTH, THICKNESS), y=-WIDTH/2 + NOTCH_DEPTH/2),
    s3d.at(s3d.box("notch upper", NOTCH_WIDTH, NOTCH_DEPTH, THICKNESS), y=WIDTH/2 - NOTCH_DEPTH/2))