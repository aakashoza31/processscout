import sand3d as s3d

PLATE_WIDTH = 406.4
PLATE_HEIGHT = 711.2
OPENING_WIDTH = 101.6
OPENING_HEIGHT = 304.8
PLATE_THICKNESS = 6.35

plate = s3d.extrude("PlateWithRectangularOpening", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), depth=PLATE_THICKNESS, on=plate.face("top").move(x=-65.42, y=16.31))