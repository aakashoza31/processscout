import sand3d as s3d

CAP_OUTER_DIAMETER = 80
CAP_THICKNESS = 15
SHAFT_DIAMETER = 30
GROOVE_WIDTH = 4
GROOVE_DEPTH = 2
HOLE_DIAMETER = 6
HOLE_CIRCLE_DIAMETER = 50
FILLET_SIZE = 0.5
HOLE_COUNT = 4

cap = s3d.cylinder("Cap", CAP_OUTER_DIAMETER, CAP_THICKNESS)
s3d.hole(cap, SHAFT_DIAMETER, depth=CAP_THICKNESS)
s3d.hole(cap, HOLE_DIAMETER, depth=CAP_THICKNESS, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_DIAMETER / 2))
groove_profile = s3d.circle(SHAFT_DIAMETER + 2 * GROOVE_WIDTH)
groove_tool = s3d.extrude("Groove tool", groove_profile, GROOVE_DEPTH)
groove_tool = s3d.at(groove_tool, z=CAP_THICKNESS / 2 - GROOVE_DEPTH / 2)
s3d.cut(cap, groove_tool)
s3d.fillet(cap, FILLET_SIZE)