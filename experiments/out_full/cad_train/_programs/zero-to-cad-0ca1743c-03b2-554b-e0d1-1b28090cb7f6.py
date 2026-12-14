import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 6.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
EDGE_CHAMFER = 1.0
SHELL_THICKNESS = 1.0

bracket = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
s3d.chamfer(bracket, EDGE_CHAMFER, edges="top bottom")
cavity = s3d.at(s3d.box("Interior cavity", BRACKET_LENGTH - 2 * SHELL_THICKNESS, BRACKET_WIDTH - 2 * SHELL_THICKNESS, BRACKET_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(bracket, cavity)
hole_frame = s3d.Frame((-HOLE_SPACING / 3, 0, 0))
s3d.hole(bracket, HOLE_DIAMETER, on=hole_frame)
boss = s3d.cylinder("Boss", HOLE_DIAMETER + 2 * SHELL_THICKNESS, BRACKET_THICKNESS - 2 * SHELL_THICKNESS)
boss = s3d.at(boss, on=hole_frame, z=SHELL_THICKNESS)
s3d.join(bracket, boss)
s3d.hole(bracket, HOLE_DIAMETER, on=hole_frame)