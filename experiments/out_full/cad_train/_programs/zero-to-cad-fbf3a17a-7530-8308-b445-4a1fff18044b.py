import sand3d as s3d

OUTER_DIAMETER = 80
WALL_THICKNESS = 5
CAP_HEIGHT = 30
GASKET_GROOVE_DEPTH = 2
GASKET_GROOVE_WIDTH = 3
TOP_STEP = 2
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_COUNT = 6

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
cap = s3d.revolve("Cap", [
    (0, 0),
    (inner_radius, 0),
    (inner_radius, CAP_HEIGHT - TOP_STEP - GASKET_GROOVE_WIDTH),
    (inner_radius + GASKET_GROOVE_DEPTH, CAP_HEIGHT - TOP_STEP - GASKET_GROOVE_WIDTH),
    (inner_radius + GASKET_GROOVE_DEPTH, CAP_HEIGHT - TOP_STEP),
    (outer_radius, CAP_HEIGHT - TOP_STEP),
    (outer_radius, CAP_HEIGHT - CHAMFER_SIZE),
    (outer_radius - CHAMFER_SIZE, CAP_HEIGHT),
    (0, CAP_HEIGHT),
])
radial_offset = outer_radius - WALL_THICKNESS / 2
hole_plane = s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
hole_frames = s3d.ring(MOUNT_HOLE_COUNT, radial_offset, on=hole_plane)
s3d.hole(cap, MOUNT_HOLE_DIAMETER, depth=WALL_THICKNESS + 0.1, on=hole_frames)