import sand3d as s3d
import math
BRACKET_LENGTH = 80
BRACKET_WIDTH = 40
BRACKET_THICKNESS = 6
WALL_THICKNESS = 2
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 5
HOLE_SPACING_X = 30
HOLE_SPACING_Y = 20
HONEY_CELL_SIDE = 3
INNER_W = BRACKET_WIDTH - 2 * WALL_THICKNESS
INNER_L = BRACKET_LENGTH - 2 * WALL_THICKNESS
HEX_VERT = HONEY_CELL_SIDE * math.sqrt(3)
HEX_HORIZ = 2 * HONEY_CELL_SIDE
HEX_DEPTH = BRACKET_THICKNESS - 2 * WALL_THICKNESS
bracket = s3d.extrude("bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH, chamfer=CHAMFER_SIZE), BRACKET_THICKNESS)
relief = s3d.at(s3d.extrude("inner relief", s3d.rect(INNER_L, INNER_W), HEX_DEPTH), z=WALL_THICKNESS)
s3d.cut(bracket, relief)
hex_tool = s3d.extrude("hex cutter", s3d.polygon(6, HONEY_CELL_SIDE), HEX_DEPTH)
hex_frames = s3d.grid(13, 9, HEX_HORIZ, 0.75 * HEX_VERT, stagger=True)
s3d.cut(bracket, s3d.at(hex_tool, on=hex_frames))
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))