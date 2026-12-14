import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
GUSSET_DEPTH = 10.0
CHAMFER_SIZE = 0.5

housing = s3d.at(s3d.box("housing", OUTER_LENGTH, OUTER_WIDTH + GUSSET_DEPTH, OUTER_HEIGHT), y=-GUSSET_DEPTH / 2)
cavity = s3d.box("cavity", OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT + 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=-WALL_THICKNESS)
s3d.cut(housing, cavity)
s3d.chamfer(housing, CHAMFER_SIZE, angle=30)