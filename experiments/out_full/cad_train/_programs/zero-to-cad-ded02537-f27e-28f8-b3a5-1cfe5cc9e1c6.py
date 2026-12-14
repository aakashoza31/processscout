import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 10.0
CENTRAL_HOLE_DIA = 12.0
GEAR_CUT_WIDTH = 40.0
GEAR_CUT_HEIGHT = 20.0
GEAR_CUT_RADIUS = 15.0
CLEARANCE_HOLE_SPACING = 30.0
CBORE_HOLE_RADIUS = 5.5
CBORE_OUTER_RADIUS = 9.0
CBORE_DEPTH = 4.0
EDGE_FILLET_RADIUS = 3.0
TOP_CHAMFER = 0.8

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=EDGE_FILLET_RADIUS), PLATE_THICKNESS + 2 * TOP_CHAMFER)
s3d.chamfer(plate, TOP_CHAMFER)
rectangular_opening = s3d.extrude("Rectangular opening", s3d.rect(GEAR_CUT_WIDTH, GEAR_CUT_HEIGHT), PLATE_THICKNESS + 2 * TOP_CHAMFER, both=True)
circular_opening = s3d.at(s3d.cylinder("Circular opening", 2 * GEAR_CUT_RADIUS, PLATE_THICKNESS + 2 * TOP_CHAMFER), x=GEAR_CUT_WIDTH / 2, z=-TOP_CHAMFER)
s3d.cut(plate, rectangular_opening, circular_opening)
