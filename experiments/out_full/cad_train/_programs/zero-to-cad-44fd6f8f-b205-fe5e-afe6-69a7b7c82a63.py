import sand3d as s3d

OUTER_RADIUS = 40.0
PULLEY_THICKNESS = 15.0
HUB_RADIUS = 12.0
SHAFT_HOLE_DIAMETER = 8.0
GROOVE_RADIUS = 30.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 3.0
FILLET_RADIUS = 0.2
KEYWAY_WIDTH = 3.0
KEYWAY_DEPTH = 2.0
MOUNTING_HOLE_DIAMETER = 4.0
MOUNTING_HOLE_PITCH = 30.0
CHAMFER_DISTANCE = 0.8

pulley = s3d.cylinder("Pulley", 2 * OUTER_RADIUS, PULLEY_THICKNESS)
s3d.hole(pulley, SHAFT_HOLE_DIAMETER)
s3d.hole(pulley, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNTING_HOLE_PITCH, MOUNTING_HOLE_PITCH))
keyway = s3d.box("Keyway", KEYWAY_WIDTH, KEYWAY_DEPTH, PULLEY_THICKNESS + 2.0)
keyway = s3d.at(keyway, x=HUB_RADIUS / 2, z=-1.0)
s3d.cut(pulley, keyway)
groove_outer = s3d.cylinder("Groove outer", 2 * (GROOVE_RADIUS + GROOVE_WIDTH / 2), GROOVE_DEPTH)
groove_outer = s3d.at(groove_outer, z=(PULLEY_THICKNESS - GROOVE_DEPTH) / 2)
groove_inner = s3d.cylinder("Groove inner", 2 * (GROOVE_RADIUS - GROOVE_WIDTH / 2), GROOVE_DEPTH + 2.0)
groove_inner = s3d.at(groove_inner, z=(PULLEY_THICKNESS - GROOVE_DEPTH) / 2 - 1.0)
s3d.cut(groove_outer, groove_inner)
s3d.cut(pulley, groove_outer)
s3d.fillet(pulley, FILLET_RADIUS, edges="top bottom")