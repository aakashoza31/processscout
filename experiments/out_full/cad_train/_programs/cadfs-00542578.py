import sand3d as s3d

PLATE_LENGTH = 6096
PLATE_HEIGHT = 3352.8
PLATE_THICKNESS = 101.6
OPENING_WIDTH = 1524
OPENING_HEIGHT = 2133.6
OPENING_X = -1676.4
OPENING_Y = 304.8

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_HEIGHT), PLATE_THICKNESS)
opening_tool = s3d.at(s3d.extrude("Opening tool", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), PLATE_THICKNESS), x=OPENING_X, y=OPENING_Y)
s3d.cut(plate, opening_tool)