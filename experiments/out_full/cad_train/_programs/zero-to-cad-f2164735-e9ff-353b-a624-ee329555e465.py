import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
COLLAR_WIDTH = 20.0
WALL_THICKNESS = 4.0
BORE_DIAMETER = 30.0
SET_SCREW_OFFSET = 5.0
HEX_FLAT_TO_FLAT = 10.0
HEX_DEPTH = WALL_THICKNESS + 2.0
CHAMFER_SIZE = 0.5
collar = s3d.tube("Collar", OUTER_DIAMETER, BORE_DIAMETER, COLLAR_WIDTH)
hex_radius = HEX_FLAT_TO_FLAT / (2.0 * 0.866)
hex_profile = s3d.polygon(6, 2 * hex_radius)
hex_tool = s3d.extrude("HexSocketCutter", hex_profile, HEX_DEPTH)
hex_tool = s3d.at(hex_tool, x=OUTER_DIAMETER / 2.0 - WALL_THICKNESS / 2.0, y=0, z=COLLAR_WIDTH / 2.0 - SET_SCREW_OFFSET - hex_radius, ry=90)
s3d.cut(collar, hex_tool)
s3d.chamfer(collar, CHAMFER_SIZE, angle=45)