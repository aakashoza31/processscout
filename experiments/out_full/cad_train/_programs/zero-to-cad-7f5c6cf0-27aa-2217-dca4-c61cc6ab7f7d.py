import sand3d as s3d
import math

SOCKET_WIDTH = 60
SOCKET_DEPTH = 40
SOCKET_HEIGHT = 20
WALL_THICKNESS = 4
SLOT_WIDTH = 8
SLOT_LENGTH = 30
SLOT_OFFSET_FROM_BOTTOM = 5
CHAMFER_ANGLE_DEG = 30
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_SPACING = 30
RIB_HEIGHT = 4
RIB_OFFSET_Z = 8

chamfer_length = SOCKET_HEIGHT * math.tan(math.radians(CHAMFER_ANGLE_DEG))
footprint = s3d.poly([(-SOCKET_WIDTH / 2 + chamfer_length, -SOCKET_DEPTH / 2), (SOCKET_WIDTH / 2 - chamfer_length, -SOCKET_DEPTH / 2), (SOCKET_WIDTH / 2, -SOCKET_DEPTH / 2 + chamfer_length), (SOCKET_WIDTH / 2, SOCKET_DEPTH / 2 - chamfer_length), (SOCKET_WIDTH / 2 - chamfer_length, SOCKET_DEPTH / 2), (-SOCKET_WIDTH / 2 + chamfer_length, SOCKET_DEPTH / 2), (-SOCKET_WIDTH / 2, SOCKET_DEPTH / 2 - chamfer_length), (-SOCKET_WIDTH / 2, -SOCKET_DEPTH / 2 + chamfer_length)])
base = s3d.extrude("socket_base", footprint, SOCKET_HEIGHT)
slot = s3d.at(s3d.box("slot_tool", SOCKET_HEIGHT + 2 * WALL_THICKNESS, SLOT_LENGTH, SOCKET_HEIGHT + 2 * WALL_THICKNESS), x=SOCKET_WIDTH / 2 + 0.001, z=-WALL_THICKNESS, anchor="bottom")
s3d.cut(base, slot)
rib = s3d.at(s3d.box("rib", SOCKET_WIDTH - 2 * WALL_THICKNESS, SOCKET_DEPTH - 2 * WALL_THICKNESS, RIB_HEIGHT), z=RIB_OFFSET_Z)
s3d.join(base, rib)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING), depth=SOCKET_HEIGHT)
