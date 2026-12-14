import sand3d as s3d

OUTER_RADIUS = 40.0
OVERALL_THICKNESS = 12.0
HUB_RADIUS = 20.0
HUB_RECESS_DEPTH = 4.0
BELT_GROOVE_RADIUS = 30.0
BELT_GROOVE_WIDTH = 5.0
BELT_GROOVE_DEPTH = 2.0
HOLE_DIAMETER = 4.0
HOLE_PATTERN_RADIUS = 15.0
FILLET_RADIUS = 0.3
CHAMFER_DISTANCE = 0.5
KEY_WIDTH = 6.0
KEY_DEPTH = 4.0

base = s3d.cylinder("base", OUTER_RADIUS * 2, OVERALL_THICKNESS)
s3d.pocket(base, s3d.circle(HUB_RADIUS * 2), depth=HUB_RECESS_DEPTH, on=base.face("top"))
groove_tool = s3d.box("belt groove tool", BELT_GROOVE_WIDTH, BELT_GROOVE_DEPTH, BELT_GROOVE_DEPTH)
groove_tool = s3d.at(groove_tool, x=BELT_GROOVE_RADIUS, z=OVERALL_THICKNESS - BELT_GROOVE_DEPTH)
s3d.cut(base, groove_tool)
key_tool = s3d.box("key tool", KEY_DEPTH, KEY_WIDTH, OVERALL_THICKNESS * 3)
key_tool = s3d.at(key_tool, x=OUTER_RADIUS - KEY_DEPTH / 2 - KEY_DEPTH / 2)
s3d.cut(base, key_tool)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(6, HOLE_PATTERN_RADIUS))
s3d.fillet(base, FILLET_RADIUS, edges="all")
s3d.chamfer(base, CHAMFER_DISTANCE, edges="all")