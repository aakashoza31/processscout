import sand3d as s3d

CHUTE_LENGTH = 80.0
OUTER_RADIUS = 30.0
WALL_THICKNESS = 4.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.5
HOLE_DIAMETER = 5.0
HOLE_ROWS = 3
HOLE_COLS = 2
HOLE_SPACING = 12.0

INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
CAVITY_DEPTH = CHUTE_LENGTH - 2 * WALL_THICKNESS

chute = s3d.cylinder("Chute", 2 * OUTER_RADIUS, CHUTE_LENGTH)
s3d.fillet(chute, FILLET_RADIUS, edges="top bottom")
cavity = s3d.cylinder("Interior cavity", 2 * INNER_RADIUS, CAVITY_DEPTH)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(chute, cavity)
rim = s3d.cylinder("Lower rim cutter", 2 * (INNER_RADIUS + CHAMFER_DISTANCE), CHAMFER_DISTANCE)
rim = s3d.at(rim, z=WALL_THICKNESS - CHAMFER_DISTANCE)
s3d.cut(chute, rim)
s3d.hole(chute, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(z=CHUTE_LENGTH), depth=2 * WALL_THICKNESS)