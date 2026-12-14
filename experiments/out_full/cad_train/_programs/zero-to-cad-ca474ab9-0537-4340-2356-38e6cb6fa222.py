import sand3d as s3d

CAP_OUTER_RADIUS = 40.0
CAP_INNER_RADIUS = 30.0
CAP_HEIGHT = 20.0
FLANGE_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 12.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5
RIB_THICKNESS = 3.0
RIB_WIDTH = 8.0
RIB_CLEARANCE = 2.0
HOLE_SPACING = 30.0

TOTAL_HEIGHT = CAP_HEIGHT + FLANGE_THICKNESS
RIB_HEIGHT = CAP_HEIGHT - FLANGE_THICKNESS - RIB_CLEARANCE
RIB_CENTER_RADIUS = (CAP_INNER_RADIUS + CAP_OUTER_RADIUS) / 2

body = s3d.cylinder("cap", CAP_OUTER_RADIUS * 2, TOTAL_HEIGHT)
opening = s3d.cylinder("opening", CAP_INNER_RADIUS * 2, CAP_HEIGHT + FLANGE_THICKNESS - 1)
body = s3d.cut(body, opening)

rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS)
rib = s3d.at(rib, x=RIB_CENTER_RADIUS, z=FLANGE_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(4, 0))
body = s3d.join(body, ribs)

holes = s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING).move(z=TOTAL_HEIGHT)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=holes)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom")