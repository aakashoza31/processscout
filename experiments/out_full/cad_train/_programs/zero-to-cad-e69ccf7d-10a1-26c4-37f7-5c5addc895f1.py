import sand3d as s3d

WIDTH = 80.0
HEIGHT = 40.0
THICKNESS = 5.0
TAPER_ANGLE = 5.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 3.0
HOLE_COUNT = 5
HOLE_SPACING = 12.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 2.0
SLOT_DEPTH = 2.5

plate = s3d.extrude("OvalPlate", s3d.ellipse(WIDTH, HEIGHT), THICKNESS, taper=TAPER_ANGLE)
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=SLOT_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))