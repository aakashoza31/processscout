import sand3d as s3d
PLATE_WIDTH = 90.0
PLATE_DEPTH = PLATE_WIDTH
PLATE_THICKNESS = 5.0
ENGRAVING_DEPTH = 1.0
LETTER_HEIGHT = 10.0
plate = s3d.box("EngravedPlate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.pocket(plate, s3d.text("Caroline", LETTER_HEIGHT), depth=ENGRAVING_DEPTH, on=plate.face("top"))