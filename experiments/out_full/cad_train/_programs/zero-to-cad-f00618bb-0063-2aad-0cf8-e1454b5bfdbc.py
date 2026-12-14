import sand3d as s3d

SOCKET_WIDTH = 80.0
SOCKET_DEPTH = 60.0
SOCKET_HEIGHT = 30.0
WALL_THICKNESS = 5.0
RIB_HEIGHT = 20.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 3.0
RIB_SPACING = 10.0
FLOOR_THICKNESS = 1.0
CHAMFER_LENGTH = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0

INNER_WIDTH = SOCKET_WIDTH - 2 * WALL_THICKNESS
INNER_DEPTH = SOCKET_DEPTH - 2 * WALL_THICKNESS
NUM_ROWS = int((INNER_DEPTH - RIB_THICKNESS) // RIB_SPACING) + 1
NUM_COLS = int((INNER_WIDTH - RIB_WIDTH) // RIB_SPACING) + 1

socket = s3d.box("socket", SOCKET_WIDTH, SOCKET_DEPTH, SOCKET_HEIGHT)
cavity = s3d.at(s3d.box("cavity", INNER_WIDTH, INNER_DEPTH, SOCKET_HEIGHT + WALL_THICKNESS), z=0)
s3d.cut(socket, cavity)

# The two holes pierce the negative-X wall at its lower and upper edges.
hole_frames = [
s3d.Frame((-SOCKET_WIDTH / 2, 0, 0), normal=(-1, 0, 0)),
s3d.Frame((-SOCKET_WIDTH / 2, 0, MOUNT_HOLE_SPACING), normal=(-1, 0, 0)),
]
s3d.hole(socket, MOUNT_HOLE_DIAMETER, on=hole_frames)

floor = s3d.at(s3d.box("floor", INNER_WIDTH, INNER_DEPTH, FLOOR_THICKNESS), z=2 * FLOOR_THICKNESS)
ribs = []
for row in range(NUM_ROWS):
    offset = (row % 2) * (RIB_SPACING / 2)
    y = -INNER_DEPTH / 2 + RIB_THICKNESS / 2 + row * RIB_SPACING
    for col in range(NUM_COLS):
        x = -INNER_WIDTH / 2 + RIB_WIDTH / 2 + offset + col * RIB_SPACING
        ribs.append(s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=x, y=y, z=FLOOR_THICKNESS))
s3d.join(socket, floor, ribs)
s3d.chamfer(socket, CHAMFER_LENGTH, angle=30)
