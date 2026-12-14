import sand3d as s3d

OUTER_RADIUS = 40.0
HUB_RADIUS = 15.0
DISC_THICKNESS = 20.0
CENTER_HOLE_DIA = 10.0
KEYWAY_WIDTH = 5.0
KEYWAY_DEPTH = 8.0
KEYWAY_CLEARANCE = 3.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 2.0
GROOVE_OFFSET = 2.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_SPACING = 20.0

pulley = s3d.extrude("Pulley", s3d.circle(OUTER_RADIUS * 2), DISC_THICKNESS)
s3d.hole(pulley, HUB_RADIUS * 2)
keyway_center = OUTER_RADIUS - KEYWAY_DEPTH / 2 - KEYWAY_CLEARANCE
keyway = s3d.at(s3d.box("Keyway", KEYWAY_DEPTH, KEYWAY_WIDTH, DISC_THICKNESS), x=keyway_center)
s3d.cut(pulley, keyway)
groove_outer = OUTER_RADIUS - GROOVE_OFFSET
groove_inner = groove_outer - GROOVE_WIDTH
groove = s3d.at(s3d.tube("Groove", groove_outer * 2, groove_inner * 2, GROOVE_DEPTH), z=DISC_THICKNESS - GROOVE_DEPTH)
s3d.cut(pulley, groove)
s3d.chamfer(pulley, CHAMFER_DIST, angle=30)