import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_RING_DIAMETER = 60.0
PLATE_THICKNESS = 8.0
CENTRAL_HOLE_DIA = 20.0
TAP_HOLE_DIA = 8.0
TAP_HOLE_OFFSET = 30.0
CORNER_RADIUS = 2.0
CHAMFER_SIZE = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0

plate = s3d.cylinder("Annular plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, INNER_RING_DIAMETER)
s3d.hole(plate, TAP_HOLE_DIA, on=s3d.ring(4, TAP_HOLE_OFFSET))
s3d.pocket(plate, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_HEIGHT, on=s3d.grid(3, 3, RIB_SPACING, RIB_SPACING, on=plate.face("bottom")))
s3d.fillet(plate, CORNER_RADIUS, edges="top")
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")