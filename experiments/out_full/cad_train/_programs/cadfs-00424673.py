import sand3d as s3d

PLATE_WIDTH = 101.6
PLATE_HEIGHT = 101.6
PLATE_DEPTH = 25.4

plate = s3d.extrude("PlateWithRectangularOpening", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_DEPTH)
s3d.pocket(plate, s3d.rect(23.622, 13.208), depth=PLATE_DEPTH, on=plate.face("top").move(y=2.72))