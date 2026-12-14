import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_DEPTH = 50.0
OVERALL_HEIGHT = 20.0
WALL_THICKNESS = 2.0
CHAMFER_SIZE = 0.8
SOCKET_WIDTH = 40.0
SOCKET_HEIGHT = 12.0
SOCKET_DEPTH = 6.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_HEIGHT = 2.0
VENT_ROWS = 3
VENT_COLS = 5
VENT_SPACING_X = 10.0
VENT_SPACING_Y = 12.0
VENT_DEPTH = 3.0
MOUNT_HOLE_DIAMETER = 2.5
MOUNT_HOLE_SPACING_X = 30.0
MOUNT_HOLE_SPACING_Y = 20.0

clearance = WALL_THICKNESS
cutter_depth = SOCKET_DEPTH + clearance

housing = s3d.box("housing", OVERALL_WIDTH, OVERALL_DEPTH, OVERALL_HEIGHT)
inner = s3d.at(
    s3d.box("inner_opening", OVERALL_WIDTH - 2 * WALL_THICKNESS,
            OVERALL_DEPTH - 2 * WALL_THICKNESS, OVERALL_HEIGHT + 2 * clearance),
    z=-clearance,
)
s3d.cut(housing, inner)

socket = s3d.at(
    s3d.box("socket_cutter", SOCKET_WIDTH, cutter_depth, SOCKET_HEIGHT),
    y=OVERALL_DEPTH / 2 - SOCKET_DEPTH / 2 + clearance / 2,
    z=OVERALL_HEIGHT / 2 - SOCKET_HEIGHT / 2,
)
s3d.cut(housing, socket)

mounting_frames = s3d.grid(
    2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y,
    on=s3d.Frame((0, -OVERALL_DEPTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)),
)
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=mounting_frames)
s3d.chamfer(housing, CHAMFER_SIZE, angle=30)
