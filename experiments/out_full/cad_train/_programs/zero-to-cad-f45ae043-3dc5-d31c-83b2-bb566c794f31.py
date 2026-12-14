import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_BEARING_DIAMETER = 30.0
HUB_THICKNESS = 20.0
BOLT_HOLE_DIAMETER = 6.0
BOLT_CIRCLE_DIAMETER = 60.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 1.0
SPLIT_GAP = 0.5

hub = s3d.cylinder("SplitHub", OUTER_DIAMETER, HUB_THICKNESS)
s3d.hole(hub, INNER_BEARING_DIAMETER)
s3d.hole(hub, BOLT_HOLE_DIAMETER, on=s3d.ring(4, BOLT_CIRCLE_DIAMETER / 2))
s3d.chamfer(hub, CHAMFER_DISTANCE)
s3d.fillet(hub, FILLET_RADIUS, edges="top")
splitter = s3d.at(s3d.box("Split cutter", OUTER_DIAMETER + 2, SPLIT_GAP, HUB_THICKNESS + 2), z=-1)
s3d.cut(hub, splitter)