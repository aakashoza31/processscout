import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CUTOUT_LENGTH = 40.0
CUTOUT_WIDTH = 30.0
EDGE_CLEARANCE = 5.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
RIB_SPACING = 8.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 0.8
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 12.0

rib_span = PLATE_WIDTH - 2 * EDGE_CLEARANCE
usable_length = PLATE_LENGTH - 2 * EDGE_CLEARANCE
rib_count = int((usable_length + RIB_SPACING) // (RIB_THICKNESS + RIB_SPACING))
first_center_x = -usable_length / 2 + RIB_THICKNESS / 2 + EDGE_CLEARANCE

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(CUTOUT_LENGTH, CUTOUT_WIDTH), depth=PLATE_THICKNESS)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, rib_span, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_THICKNESS + RIB_SPACING), x=2.0, z=PLATE_THICKNESS)
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")
s3d.fillet(plate, FILLET_RADIUS, edges="bottom")