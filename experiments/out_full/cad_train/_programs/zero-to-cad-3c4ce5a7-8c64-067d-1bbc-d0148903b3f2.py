import sand3d as s3d

CHUTE_LENGTH = 80.0
CHUTE_OUTER_RADIUS = 30.0
CHUTE_WALL_THICKNESS = 3.0
CHAMFER_SIZE = 2.0

chute = s3d.cylinder("Chute", 2 * CHUTE_OUTER_RADIUS, CHUTE_LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity cutter", 2 * (CHUTE_OUTER_RADIUS - CHUTE_WALL_THICKNESS), CHUTE_LENGTH - 2 * CHUTE_WALL_THICKNESS), z=CHUTE_WALL_THICKNESS)
s3d.cut(chute, cavity)
opening = s3d.at(s3d.box("Side opening cutter", CHUTE_OUTER_RADIUS, 2 * CHUTE_OUTER_RADIUS, 2 * CHUTE_OUTER_RADIUS), x=-CHUTE_OUTER_RADIUS / 2, y=CHUTE_LENGTH / 2, z=-CHUTE_OUTER_RADIUS)
s3d.cut(chute, opening)
s3d.chamfer(chute, CHAMFER_SIZE, edges="top")