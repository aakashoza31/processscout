import sand3d as s3d

OUTER_DIAMETER = 80
WALL_THICKNESS = 3
CAP_HEIGHT = 20
BOTTOM_THICKNESS = 4
LATCH_WIDTH = 8
LATCH_HEIGHT = 5
LATCH_LENGTH = 12
NUM_LATCHES = 4
FILLET_RADIUS = 0.5
CHAMFER_DIST = 0.4
OVERLAP = 0.6

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
cap = s3d.tube("Cap", OUTER_DIAMETER, inner_radius * 2, CAP_HEIGHT)
s3d.fillet(cap, FILLET_RADIUS, edges="top")
latch_center_radius = outer_radius + LATCH_LENGTH / 2 - OVERLAP
latches = s3d.at(s3d.box("Latch", LATCH_LENGTH, LATCH_WIDTH, LATCH_HEIGHT), on=s3d.ring(NUM_LATCHES, latch_center_radius), z=CAP_HEIGHT - LATCH_HEIGHT)
s3d.join(cap, latches)
s3d.chamfer(cap, CHAMFER_DIST, edges="bottom")