import sand3d as s3d

SOCKET_WIDTH = 80.0
SOCKET_DEPTH = 60.0
SOCKET_HEIGHT = 30.0
WALL_THICKNESS = 5.0
HEX_FLAT_TO_FLAT = 15.0
HEX_DEPTH = 4.0
MOUNT_HOLE_DIAMETER = 5.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.0
HOLE_ROWS = 2
HOLES_PER_ROW = 5
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 15.0
HOLE_OFFSET_Y = 10.0

socket = s3d.box("Socket", SOCKET_WIDTH, SOCKET_DEPTH, SOCKET_HEIGHT)
cavity = s3d.at(s3d.box("cavity", SOCKET_WIDTH - 2 * WALL_THICKNESS, SOCKET_DEPTH - 2 * WALL_THICKNESS, SOCKET_HEIGHT - WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(socket, cavity)
hex_profile = s3d.polygon(6, HEX_FLAT_TO_FLAT)
hex_cut = s3d.extrude("hex seat", hex_profile, HEX_DEPTH + WALL_THICKNESS)
s3d.cut(socket, hex_cut)
hole_frames = s3d.grid(HOLES_PER_ROW, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(y=HOLE_OFFSET_Y - HOLE_SPACING_Y / 2)
s3d.hole(socket, MOUNT_HOLE_DIAMETER, on=hole_frames)
s3d.fillet(socket, FILLET_RADIUS, edges="top")
s3d.chamfer(socket, CHAMFER_DISTANCE, edges="side")