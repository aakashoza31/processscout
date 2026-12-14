import sand3d as s3d

OUTER_DIAMETER = 80.0
CAP_THICKNESS = 12.0
INNER_CAVITY_DIAMETER = 40.0
INNER_CAVITY_DEPTH = 8.0
VENT_HOLE_DIAMETER = 5.0
VENT_HOLE_COUNT = 8
VENT_HOLE_RADIUS = (INNER_CAVITY_DIAMETER / 2 + OUTER_DIAMETER / 2) / 2
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_LENGTH = OUTER_DIAMETER / 2 - RIB_WIDTH / 2
RIB_OFFSET = INNER_CAVITY_DIAMETER / 2 + RIB_WIDTH / 2
CHAMFER_DISTANCE = 1.0
GROOVE_OUTER_RADIUS = OUTER_DIAMETER / 2 - 2
GROOVE_INNER_RADIUS = OUTER_DIAMETER / 2 - 5
GROOVE_DEPTH = 1.0

cap = s3d.cylinder("cap", OUTER_DIAMETER, CAP_THICKNESS)
s3d.pocket(cap, s3d.circle(INNER_CAVITY_DIAMETER), depth=INNER_CAVITY_DEPTH, on=cap.face("bottom"))
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT), x=RIB_OFFSET, z=CAP_THICKNESS)
rib_cross = s3d.at(s3d.extrude("cross_rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_HEIGHT), y=RIB_OFFSET, z=CAP_THICKNESS)
s3d.join(cap, rib, rib_cross)
s3d.hole(cap, VENT_HOLE_DIAMETER, depth=CAP_THICKNESS + RIB_HEIGHT + 2 * VENT_HOLE_DIAMETER, on=s3d.ring(VENT_HOLE_COUNT, VENT_HOLE_RADIUS).move(z=CAP_THICKNESS + RIB_HEIGHT))
groove_tool = s3d.extrude("groove_tool", s3d.circle(GROOVE_OUTER_RADIUS * 2), GROOVE_DEPTH)
groove_inner = s3d.cylinder("groove_inner", GROOVE_INNER_RADIUS * 2, GROOVE_DEPTH)
s3d.cut(groove_tool, groove_inner)
s3d.at(groove_tool, z=CAP_THICKNESS - GROOVE_DEPTH)
s3d.cut(cap, groove_tool)
s3d.chamfer(cap, CHAMFER_DISTANCE, angle=10)