import sand3d as s3d
import math

OUTER_SIZE = 80.0
THICKNESS = 5.0
HEX_DIAMETER = 20.0
TRIANGLE_SIDE = 10.0
TRIANGLE_SPACING = 20.0
GRID_ROWS = 3
GRID_COLS = 3
CHAMFER_SIZE = 1.0

inner_size = OUTER_SIZE - 2 * THICKNESS
cutter_depth = OUTER_SIZE + 2 * CHAMFER_SIZE
triangle_diameter = TRIANGLE_SIDE / math.sin(math.pi / 3)

shell = s3d.box("Shell", OUTER_SIZE, OUTER_SIZE, OUTER_SIZE)
inner = s3d.at(s3d.box("Inner cavity", inner_size, inner_size, inner_size), z=THICKNESS)
s3d.cut(shell, inner)
s3d.chamfer(shell, CHAMFER_SIZE, angle=30)
hex_tool = s3d.at(s3d.extrude("Hexagonal through cutter", s3d.polygon(6, HEX_DIAMETER), cutter_depth, both=True), z=OUTER_SIZE / 2)
s3d.cut(shell, hex_tool)
side_frames = s3d.grid(GRID_COLS, GRID_ROWS, TRIANGLE_SPACING, TRIANGLE_SPACING, on=s3d.Frame((0, 0, OUTER_SIZE / 2), normal=(0, 1, 0), up=(0, 0, 1)))
triangle_tool = s3d.at(s3d.extrude("Triangular through cutter", s3d.polygon(3, triangle_diameter), cutter_depth, both=True), rx=90)
triangle_tools = s3d.at(triangle_tool, on=side_frames)
s3d.cut(shell, triangle_tools)