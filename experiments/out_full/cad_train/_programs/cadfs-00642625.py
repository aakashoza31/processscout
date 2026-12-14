import sand3d as s3d
PLATE_WIDTH = 1498.6
PLATE_HEIGHT = 1016.0
PLATE_THICKNESS = 25.4
OPENING_WIDTH = 304.8
OPENING_HEIGHT = 304.8
OPENING_CENTER_OFFSET_X = 393.7
OPENING_CENTER_Y = 330.2
plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
cutter = s3d.extrude("Opening cutter", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), PLATE_THICKNESS * 2.0)
opening_y = OPENING_CENTER_Y - PLATE_HEIGHT / 2.0
cutters = s3d.at(cutter, on=[s3d.Frame((-OPENING_CENTER_OFFSET_X, opening_y, -PLATE_THICKNESS / 2.0)), s3d.Frame((OPENING_CENTER_OFFSET_X, opening_y, -PLATE_THICKNESS / 2.0))])
s3d.cut(plate, cutters)