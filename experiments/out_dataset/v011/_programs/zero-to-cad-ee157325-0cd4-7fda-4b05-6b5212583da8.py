import sand3d as s3d

OUTER_DIAMETER = 80.0
HEIGHT = 30.0
WALL_THICKNESS = 3.0
STEP_HEIGHT = 15.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 8.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 25.0
VENT_SLOT_WIDTH = 10.0
VENT_SLOT_LENGTH = 30.0
VENT_SLOT_DEPTH = 2.0
VENT_ROWS = 2
VENT_COLS = 3
VENT_SPACING_X = 20.0
VENT_SPACING_Y = 20.0

outer_radius = OUTER_DIAMETER / 2
inner_radius_bottom = outer_radius - WALL_THICKNESS
inner_radius_top = inner_radius_bottom - 5
shell = s3d.revolve("parametric_shell", [
    (0, 0),
    (outer_radius + RIB_WIDTH, 0),
    (outer_radius + RIB_WIDTH, RIB_HEIGHT),
    (outer_radius, RIB_HEIGHT),
    (outer_radius, HEIGHT - CHAMFER_SIZE),
    (outer_radius - CHAMFER_SIZE, HEIGHT),
    (inner_radius_top, HEIGHT),
    (inner_radius_bottom, STEP_HEIGHT),
    (inner_radius_bottom, 0),
])
s3d.hole(shell, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))