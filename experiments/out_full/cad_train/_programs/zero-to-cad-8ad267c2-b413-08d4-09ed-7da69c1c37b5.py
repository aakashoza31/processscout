import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 50.0
BASE_THICKNESS = 6.0
WALL_THICKNESS = 1.5
RIDGE_THICKNESS = 3.0
RIDGE_HEIGHT = 5.0
HEAT_SEAT_WIDTH = 60.0
HEAT_SEAT_DEPTH = 30.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_LENGTH = 30.0
VENT_SLOT_SPACING = 5.0
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_MARGIN = 5.0
CHAMFER_SIZE = 0.5

outer_y_min = -OUTER_DEPTH / 2
outer_y_max = OUTER_DEPTH / 2 + RIDGE_THICKNESS
outer_depth = outer_y_max - outer_y_min
face_center_y = (outer_y_max + outer_y_min) / 2
body = s3d.box("Enclosure", OUTER_WIDTH, outer_depth, BASE_THICKNESS)
s3d.at(body, y=face_center_y)
s3d.chamfer(body, CHAMFER_SIZE)

cavity_width = OUTER_WIDTH - 2 * WALL_THICKNESS
cavity_depth = outer_depth - 2 * WALL_THICKNESS
cavity_height = BASE_THICKNESS - WALL_THICKNESS
cavity = s3d.at(s3d.box("Interior cavity", cavity_width, cavity_depth, cavity_height + WALL_THICKNESS), y=face_center_y, z=WALL_THICKNESS)
s3d.cut(body, cavity)

num_slots = int((OUTER_WIDTH - 2 * VENT_SLOT_SPACING) // (VENT_SLOT_WIDTH + VENT_SLOT_SPACING))
start_x = -OUTER_WIDTH / 2 + VENT_SLOT_SPACING + VENT_SLOT_WIDTH / 2
vents = s3d.at(s3d.box("Vent slot", VENT_SLOT_WIDTH, VENT_SLOT_LENGTH, BASE_THICKNESS + 2), x=start_x, y=face_center_y - OUTER_DEPTH / 2 - 0.01, z=BASE_THICKNESS / 2)
s3d.cut(body, s3d.at(vents, on=s3d.grid(num_slots, 1, VENT_SLOT_WIDTH + VENT_SLOT_SPACING)))

seat = s3d.at(s3d.box("Heat seat recess", HEAT_SEAT_WIDTH, RIDGE_HEIGHT + 1, HEAT_SEAT_DEPTH), y=-OUTER_DEPTH / 2 + RIDGE_HEIGHT / 2, z=BASE_THICKNESS / 2)
s3d.cut(body, seat)

mount_y1 = -OUTER_DEPTH / 2 + MOUNT_HOLE_MARGIN
mount_y2 = OUTER_DEPTH / 2 + RIDGE_THICKNESS - MOUNT_HOLE_MARGIN
mount_x = OUTER_WIDTH / 2 - WALL_THICKNESS / 2
right = s3d.Frame((mount_x, mount_y1, BASE_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))
left = s3d.Frame((-mount_x, mount_y1, BASE_THICKNESS / 2), normal=(-1, 0, 0), up=(0, 0, 1))
side_holes = [right, right.move(y=mount_y2 - mount_y1), left, left.move(y=mount_y2 - mount_y1)]
s3d.hole(body, MOUNT_HOLE_DIA, depth=WALL_THICKNESS + 2, on=side_holes)