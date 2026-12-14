import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 15.0
HUB_DIAMETER = 30.0
GROOVE_DEPTH = 4.0
GROOVE_WIDTH = 6.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = HUB_DIAMETER / 2.0
FILLET_RADIUS = 2.0

result = s3d.cylinder("FilletedGroovedDisc", OUTER_DIAMETER, THICKNESS)
groove = s3d.at(s3d.cylinder("GrooveCutter", OUTER_DIAMETER - 2 * GROOVE_DEPTH, GROOVE_WIDTH), z=(THICKNESS - GROOVE_WIDTH) / 2)
s3d.cut(result, groove)
keyway = s3d.at(s3d.box("KeywayCutter", KEYWAY_WIDTH, HUB_DIAMETER, THICKNESS + THICKNESS / 5), z=-THICKNESS / 10)
s3d.cut(result, keyway)
s3d.fillet(result, FILLET_RADIUS, edges="all")