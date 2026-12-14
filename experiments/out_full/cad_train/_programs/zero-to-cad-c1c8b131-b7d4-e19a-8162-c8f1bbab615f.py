import sand3d as s3d

OUTER_WIDTH = 60.0
OUTER_DEPTH = 40.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
BOTTOM_RIB_HEIGHT = 2.0
SOCKET_WIDTH = 30.0
SOCKET_DEPTH = 15.0
SOCKET_RECESS_DEPTH = 8.0
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET = 8.0

outer = s3d.box("ParametricEnclosure", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
cavity = s3d.at(s3d.box("Cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - BOTTOM_RIB_HEIGHT + WALL_THICKNESS), z=BOTTOM_RIB_HEIGHT)
s3d.cut(outer, cavity)
socket = s3d.at(s3d.box("SocketRecess", SOCKET_WIDTH, SOCKET_RECESS_DEPTH, SOCKET_DEPTH), y=OUTER_DEPTH / 2 - SOCKET_RECESS_DEPTH / 2, z=OUTER_HEIGHT / 2 - SOCKET_DEPTH / 2)
s3d.cut(outer, socket)
mount_y = OUTER_DEPTH / 2 - WALL_THICKNESS - MOUNT_HOLE_OFFSET
side_frames = [s3d.Frame((x, y, OUTER_HEIGHT / 2), normal=(1 if x < 0 else -1, 0, 0), up=(0, 0, 1)) for x in (-OUTER_WIDTH / 2, OUTER_WIDTH / 2) for y in (-mount_y, mount_y)]
s3d.hole(outer, MOUNT_HOLE_DIAMETER, depth=WALL_THICKNESS + 2, on=side_frames)