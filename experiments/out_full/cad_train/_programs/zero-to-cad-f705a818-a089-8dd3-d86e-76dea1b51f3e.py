import sand3d as s3d

OUTER_DIAMETER = 80
HUB_DIAMETER = 30
PULLEY_WIDTH = 12
SHAFT_BORE_DIAMETER = 8
KNURL_DIAMETER = 2
KNURL_HEIGHT = 1
KNURL_COUNT = 30
CHAMFER_DISTANCE = 0.8
SET_SCREW_DIAMETER = 4
SET_SCREW_DEPTH = 10
OUTER_GROOVE_DEPTH = 2
OUTER_GROOVE_WIDTH = 5

pulley = s3d.cylinder("Pulley", OUTER_DIAMETER, PULLEY_WIDTH)
s3d.hole(pulley, SHAFT_BORE_DIAMETER)
groove_radius = OUTER_DIAMETER / 2 - OUTER_GROOVE_DEPTH / 2
groove_z = (PULLEY_WIDTH - OUTER_GROOVE_WIDTH) / 2
groove = s3d.at(s3d.cylinder("Outer groove", groove_radius * 2, OUTER_GROOVE_WIDTH), z=groove_z)
s3d.cut(pulley, groove)
screw = s3d.at(s3d.cylinder("Set screw cutter", SET_SCREW_DIAMETER, SET_SCREW_DEPTH), y=HUB_DIAMETER / 2 - SET_SCREW_DEPTH, z=0, ry=90)
s3d.cut(pulley, screw)