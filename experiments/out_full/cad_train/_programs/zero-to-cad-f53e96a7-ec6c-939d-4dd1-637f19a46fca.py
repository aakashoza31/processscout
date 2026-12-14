import sand3d as s3d

BASE_WIDTH = 60.0
BASE_THICKNESS = 10.0
EXTENSION_LENGTH = 30.0
EXTENSION_TAPER = 20.0
BRACKET_DEPTH = 8.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_Y = 5.0
HOLE_OFFSET_X = BASE_WIDTH / 2.0
HOLE_DEPTH = BRACKET_DEPTH - 1.0
RIB_WIDTH = BASE_WIDTH * 0.3
RIB_HEIGHT = BASE_THICKNESS * 0.6
RIB_DEPTH = BRACKET_DEPTH * 0.5

bracket = s3d.extrude("bracket", s3d.poly([
    (-BASE_WIDTH / 2, -20),
    (BASE_WIDTH / 2, -20),
    (BASE_WIDTH / 2, -10),
    (10, 20),
    (-10, 20),
    (-BASE_WIDTH / 2, -10),
]), BRACKET_DEPTH)
s3d.hole(bracket, HOLE_DIAMETER, on=(0, -15), depth=HOLE_DEPTH)
pocket = s3d.box("pocket_tool", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH + BRACKET_DEPTH * 0.1)
pocket = s3d.at(pocket, x=0, y=-15, z=-BRACKET_DEPTH * 0.1)
s3d.cut(bracket, pocket)