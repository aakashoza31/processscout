import sand3d as s3d

OUTER_LENGTH = 92.0
OUTER_WIDTH = 68.0
OUTER_HEIGHT = 45.0
WALL_THICKNESS = 4.0
BOTTOM_THICKNESS = 5.0
POCKET_LENGTH = 50.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 18.0
POCKET_STEP_LENGTH = 20.0
POCKET_STEP_HEIGHT = 8.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 10.0
VENT_HOLE_DIA = 4.0
VENT_HOLE_SPACING = 20.0

inner_length = OUTER_LENGTH - 2 * WALL_THICKNESS
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_height = OUTER_HEIGHT - BOTTOM_THICKNESS + WALL_THICKNESS
clearance = WALL_THICKNESS
case = s3d.box("case", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
cavity = s3d.at(s3d.box("cavity", inner_length, inner_width, inner_height), z=BOTTOM_THICKNESS)
s3d.cut(case, cavity)
s3d.fillet(case, FILLET_RADIUS, edges="side")
px = OUTER_LENGTH / 2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIA / 2
py = OUTER_WIDTH / 2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIA / 2
s3d.hole(case, MOUNT_HOLE_DIA, depth=BOTTOM_THICKNESS + 2 * clearance, on=s3d.grid(2, 2, 2 * px, 2 * py))
vent_count = int(inner_width // VENT_HOLE_SPACING)
vent_start_y = -(OUTER_WIDTH / 2 - WALL_THICKNESS - VENT_HOLE_SPACING / 2)
side_frame = s3d.Frame((OUTER_LENGTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(case, VENT_HOLE_DIA, depth=WALL_THICKNESS + 2 * clearance, on=s3d.grid(1, vent_count, 0, VENT_HOLE_SPACING, on=side_frame.move(z=vent_start_y)))