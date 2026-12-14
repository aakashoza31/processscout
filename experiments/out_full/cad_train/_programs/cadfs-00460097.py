import sand3d as s3d

OUTER_RADIUS = 30
BODY_HEIGHT = 73
CAP_THICKNESS = 3.5
RECESS_DIAMETER = 51
RECESS_RADIUS = RECESS_DIAMETER / 2
RECESS_DEPTH = CAP_THICKNESS
EDGE_RADIUS = 1

part = s3d.cylinder("Part", OUTER_RADIUS * 2, BODY_HEIGHT + CAP_THICKNESS)
s3d.pocket(part, s3d.circle(RECESS_DIAMETER), depth=RECESS_DEPTH, on=part.face("top"))
s3d.fillet(part, EDGE_RADIUS, edges="top")
s3d.fillet(part, EDGE_RADIUS, edges="bottom")