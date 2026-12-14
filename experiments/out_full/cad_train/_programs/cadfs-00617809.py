import sand3d as s3d

OUTER_WIDTH = 571.5
OUTER_HEIGHT = 333.375
OPENING_WIDTH = 222.25
OPENING_HEIGHT = 66.675
PLATE_DEPTH = 19.05
EXTRUSION_OFFSET = 25.4

plate = s3d.extrude("RectangularPlate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), PLATE_DEPTH)
s3d.pocket(plate, s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), depth=PLATE_DEPTH, on=plate.face("top"))