import sand3d as s3d

CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 60.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 3.0
OIL_GROOVE_WIDTH = 30.0
OIL_GROOVE_DEPTH = 4.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 35.0

chute = s3d.box("Chute", CHUTE_LENGTH, CHUTE_WIDTH, CHUTE_HEIGHT)
cavity = s3d.at(s3d.box("Cavity cutter", CHUTE_LENGTH - 2 * WALL_THICKNESS, CHUTE_WIDTH - 2 * WALL_THICKNESS, CHUTE_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(chute, cavity)
groove = s3d.at(s3d.box("Oil groove cutter", CHUTE_LENGTH + WALL_THICKNESS, OIL_GROOVE_WIDTH, OIL_GROOVE_DEPTH), z=WALL_THICKNESS)
s3d.cut(chute, groove)
s3d.chamfer(chute, CHAMFER_DISTANCE, edges="side", angle=89)
s3d.fillet(chute, FILLET_RADIUS, edges="top")
s3d.hole(chute, HOLE_DIAMETER, on=s3d.Frame((0, CHUTE_WIDTH / 2, CHUTE_HEIGHT / 2), normal=(0, 1, 0)))