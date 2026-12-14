import sand3d as s3d

HORIZONTAL_LENGTH = 60.0
VERTICAL_LENGTH = 80.0
VERTICAL_WIDTH = 20.0
BRACKET_THICKNESS = 10.0
WALL_THICKNESS = 1.6
SLOT_LENGTH = 20.0
SLOT_WIDTH = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 25.0
HOLE_SPACING_Y = 5.0

bracket = s3d.extrude("LBracket", s3d.poly([(-30.0, -40.0), (30.0, -40.0), (30.0, -20.0), (-10.0, -20.0), (-10.0, 40.0), (-30.0, 40.0)]), BRACKET_THICKNESS)
cavity = s3d.at(s3d.extrude("ShellCavity", s3d.poly([(-28.4, -38.4), (28.4, -38.4), (28.4, -21.6), (-11.6, -21.6), (-11.6, 38.4), (-28.4, 38.4)]), BRACKET_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(bracket, cavity)
slot = s3d.at(s3d.extrude("SlotCutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BRACKET_THICKNESS), x=-20.0, z=BRACKET_THICKNESS / 2, rz=45.0)
s3d.cut(bracket, slot)
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-5.0, y=-30.0))