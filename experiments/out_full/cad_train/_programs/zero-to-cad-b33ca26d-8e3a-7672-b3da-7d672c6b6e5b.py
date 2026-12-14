import sand3d as s3d
import math
BRACKET_LENGTH = 60.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 8.0
HEX_BASE_DIAMETER = 45.0
CENTRAL_HOLE_DIAMETER = 8.0
HEX_PATTERN_DIAMETER = 6.0
HEX_PATTERN_DEPTH = 1.5
HEX_PATTERN_SPACING = 12.0
MOUNTING_HOLE_DIAMETER = 4.0
MOUNTING_HOLE_OFFSET = 10.0
EDGE_CHAMFER = 0.5
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_SPACING = 15.0
plate = s3d.extrude("Bracket", s3d.polygon(6, HEX_BASE_DIAMETER), BRACKET_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 2, BRACKET_LENGTH - 2 * MOUNTING_HOLE_OFFSET, BRACKET_WIDTH - 2 * MOUNTING_HOLE_OFFSET))
pocket_tool = s3d.extrude("Pattern cutter", s3d.polygon(6, HEX_PATTERN_DIAMETER), HEX_PATTERN_DEPTH)
pocket_tool = s3d.at(pocket_tool, z=BRACKET_THICKNESS - HEX_PATTERN_DEPTH)
pocket_tools = s3d.at(pocket_tool, on=s3d.grid(5, 2, HEX_PATTERN_SPACING, HEX_PATTERN_SPACING))
s3d.cut(plate, pocket_tools)
s3d.chamfer(plate, EDGE_CHAMFER)
rib = s3d.extrude("Underside rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_HEIGHT)
rib = s3d.at(rib, z=-RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(4, 1, RIB_SPACING))
s3d.join(plate, ribs)