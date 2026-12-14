import sand3d as s3d

PLATE_WIDTH = 30.0
PLATE_HEIGHT = 30.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
ENGRAVING_DEPTH = 1.5
ENGRAVING_SIZE = 9.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=[(-10.0, 10.0)])
s3d.pocket(plate, s3d.text("M.H", ENGRAVING_SIZE), depth=ENGRAVING_DEPTH, on=plate.face("top").move(x=-4.0, y=-5.0))