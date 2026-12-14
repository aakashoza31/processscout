import sand3d as s3d
import math
BODY_DIAMETER = 70
BODY_HEIGHT = 30
TOP_CHAMFER = 2
HEX_SOCKET_DEPTH = 8
HEX_ACROSS_FLATS = 10
SLOT_WIDTH = 6
SLOT_LENGTH = 20
body = s3d.cylinder("Body", BODY_DIAMETER, BODY_HEIGHT)
s3d.chamfer(body, TOP_CHAMFER, edges="top", angle=45)
hex_diameter = HEX_ACROSS_FLATS / math.sqrt(3)
hex_tool = s3d.extrude("Hex socket tool", s3d.polygon(6, hex_diameter), HEX_SOCKET_DEPTH)
hex_tool = s3d.at(hex_tool, z=BODY_HEIGHT-HEX_SOCKET_DEPTH)
# polygon vertex orientation is along +X; rotate to source's 30 degree phase
hex_tool = s3d.transform(hex_tool, rz=30)
s3d.cut(body, hex_tool)
slot_tool = s3d.extrude("Slot tool", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), HEX_SOCKET_DEPTH)
slot_tool = s3d.at(slot_tool, y=SLOT_LENGTH/2, z=BODY_HEIGHT-HEX_SOCKET_DEPTH)
s3d.cut(body, slot_tool)