import sand3d as s3d
SOCKET_WIDTH = 40.0
SOCKET_DEPTH = 30.0
WALL_THICKNESS = 4.0
BASE_THICKNESS = 12.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 6.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIA = 3.0

outer_width = SOCKET_WIDTH + 2 * WALL_THICKNESS
outer_depth = SOCKET_DEPTH + 2 * WALL_THICKNESS
base = s3d.extrude("Socket", s3d.poly([(-outer_width / 2, -outer_depth / 2), (outer_width / 2, -outer_depth / 2), (outer_width / 2, outer_depth / 2 - CHAMFER_SIZE), (outer_width / 2 - CHAMFER_SIZE, outer_depth / 2), (-outer_width / 2, outer_depth / 2)]), BASE_THICKNESS)
s3d.hole(base, MOUNT_HOLE_DIA, on=[(-outer_width / 2 + WALL_THICKNESS / 2, 0), (outer_width / 2 - WALL_THICKNESS / 2, 0)])
cavity_profile = s3d.poly([(WALL_THICKNESS, WALL_THICKNESS), (WALL_THICKNESS + SOCKET_WIDTH, WALL_THICKNESS), (WALL_THICKNESS + SOCKET_WIDTH, WALL_THICKNESS + SOCKET_DEPTH), (WALL_THICKNESS + SOCKET_WIDTH - 6, WALL_THICKNESS + SOCKET_DEPTH), (WALL_THICKNESS + SOCKET_WIDTH - 6, WALL_THICKNESS + SOCKET_DEPTH - 8), (WALL_THICKNESS + 6, WALL_THICKNESS + SOCKET_DEPTH - 8), (WALL_THICKNESS + 6, WALL_THICKNESS + SOCKET_DEPTH), (WALL_THICKNESS, WALL_THICKNESS + SOCKET_DEPTH)])
cavity = s3d.extrude("Cavity tool", cavity_profile, BASE_THICKNESS - WALL_THICKNESS)
s3d.cut(base, cavity)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, SOCKET_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT), z=0)
s3d.join(base, rib)