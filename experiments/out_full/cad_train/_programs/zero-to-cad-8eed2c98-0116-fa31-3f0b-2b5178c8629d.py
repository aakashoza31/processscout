import sand3d as s3d

OUTER_DIAMETER = 80.0
HUB_DIAMETER = 30.0
PULLEY_THICKNESS = 12.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 4.0
SET_SCREW_DIAMETER = 3.0
SET_SCREW_DEPTH = 6.0
CHAMFER_SIZE = 1.0

pulley = s3d.cylinder("Pulley", OUTER_DIAMETER, PULLEY_THICKNESS)
hole_circle_radius = HUB_DIAMETER / 2 * 0.7
s3d.hole(pulley, SET_SCREW_DIAMETER, on=s3d.ring(6, hole_circle_radius).move(z=PULLEY_THICKNESS), depth=SET_SCREW_DEPTH)
keyway = s3d.extrude("Keyway", s3d.rect(KEYWAY_WIDTH, KEYWAY_DEPTH, chamfer=CHAMFER_SIZE), KEYWAY_DEPTH)
keyway = s3d.at(keyway, x=HUB_DIAMETER / 2, z=PULLEY_THICKNESS - KEYWAY_DEPTH)
s3d.cut(pulley, keyway)