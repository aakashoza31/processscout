import sand3d as s3d
import math

CAP_DIAMETER = 60.0
CAP_HEIGHT = 20.0
BOTTOM_THICKNESS = 4.0
WALL_THICKNESS = 5.0
SOCKET_DIAMETER = 30.0
SOCKET_DEPTH = 12.0
CHAMFER_ANGLE = 30.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_COUNT = 4
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 4.0
HEX_FLAT_DISTANCE = 6.0
HEX_DEPTH = WALL_THICKNESS
SLOT_WIDTH = 6.0
SLOT_LENGTH = 12.0

bevel_distance = WALL_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE))
body = s3d.cylinder("cap", CAP_DIAMETER, CAP_HEIGHT)
s3d.chamfer(body, bevel_distance, edges="top")
s3d.hole(body, SOCKET_DIAMETER, depth=SOCKET_DEPTH, csk=(SOCKET_DIAMETER + 2 * bevel_distance, 90), on=s3d.Frame((0, 0, CAP_HEIGHT)))
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, CAP_DIAMETER / 2 - WALL_THICKNESS / 2))
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_WIDTH), x=CAP_DIAMETER / 2 - WALL_THICKNESS - RIB_THICKNESS / 2, z=BOTTOM_THICKNESS)
s3d.join(body, rib)
slot_depth = WALL_THICKNESS * 2
slot = s3d.at(s3d.box("slot tool", slot_depth, SLOT_WIDTH, SLOT_LENGTH), x=-CAP_DIAMETER / 2 + slot_depth / 2, z=CAP_HEIGHT / 2)
s3d.cut(body, slot)
hex_tool = s3d.extrude("hex tool", s3d.polygon(6, 2 * HEX_FLAT_DISTANCE / math.sqrt(3)), HEX_DEPTH)
hex_tool = s3d.at(hex_tool, x=CAP_DIAMETER / 2 - HEX_DEPTH, y=0, z=CAP_HEIGHT / 2, ry=90)
s3d.cut(body, hex_tool)
