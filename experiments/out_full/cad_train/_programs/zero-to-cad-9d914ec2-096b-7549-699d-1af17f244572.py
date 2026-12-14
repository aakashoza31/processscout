import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 8.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 2.0
FILLET_RADIUS = 2.0
EDGE_CHAMFER = 0.5
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 30.0
NUM_HOLES_X = 2
NUM_HOLES_Y = 2
RIB_HEIGHT = 2.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0
PENETRATION = 0.2

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.chamfer(plate, EDGE_CHAMFER, edges="bottom")
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES_X, NUM_HOLES_Y, HOLE_SPACING_X, HOLE_SPACING_Y))

rib_total_height = RIB_HEIGHT + PENETRATION
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_SPACING), rib_total_height)
ribs = s3d.at(rib, on=s3d.grid(4, 1, RIB_SPACING).move(x=-4), z=PLATE_THICKNESS - PENETRATION)
s3d.join(plate, ribs)