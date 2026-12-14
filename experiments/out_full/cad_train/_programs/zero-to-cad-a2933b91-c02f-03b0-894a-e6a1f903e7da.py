import sand3d as s3d
import math

OUTER_DIA = 30.0
INNER_FLAT = 10.0
COLLAR_LEN = 12.0
RIM_LEN = 3.0
SET_SCREW_DIA = 4.0
SET_SCREW_OFFSET = 5.0
CHAMFER = 0.5
RIB_WIDTH = 4.0
RIB_DEPTH = 2.0
RIB_HEIGHT = 4.0

outer_radius = OUTER_DIA / 2.0
hex_radius = INNER_FLAT / math.sqrt(3)
hex_circumdiameter = hex_radius
set_screw_len = outer_radius - hex_radius - 0.5

collar = s3d.at(s3d.cylinder("Collar", OUTER_DIA, COLLAR_LEN), x=-0.5)
hex_tool = s3d.at(s3d.extrude("Hex bore tool", s3d.polygon(6, hex_circumdiameter), COLLAR_LEN + 2), x=-0.5, z=-1)
s3d.cut(collar, hex_tool)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), x=outer_radius - RIB_DEPTH / 2 - 0.5, z=COLLAR_LEN / 2)
s3d.join(collar, rib)
screw_frame = s3d.Frame((outer_radius - 0.5, 0, SET_SCREW_OFFSET), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(collar, SET_SCREW_DIA, depth=set_screw_len, on=screw_frame)
s3d.chamfer(collar, CHAMFER, edges="top")