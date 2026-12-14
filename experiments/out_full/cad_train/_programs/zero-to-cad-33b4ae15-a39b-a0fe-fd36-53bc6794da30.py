import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
NOTCH_WIDTH = 20.0
NOTCH_DEPTH = 4.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
EDGE_FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5

plate = s3d.extrude("ColdRolledPlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.fillet(plate, EDGE_FILLET_RADIUS, edges="bottom")
s3d.pocket(plate, s3d.rect(NOTCH_WIDTH, PLATE_WIDTH + PLATE_THICKNESS), depth=NOTCH_DEPTH,
           on=plate.face("top").move(x=-PLATE_LENGTH / 2 + NOTCH_WIDTH / 2))
s3d.hole(plate, HOLE_DIAMETER,
         on=s3d.grid(2, 1, HOLE_SPACING_X).move(y=-PLATE_WIDTH / 2 + HOLE_SPACING_Y / 2))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="bottom")