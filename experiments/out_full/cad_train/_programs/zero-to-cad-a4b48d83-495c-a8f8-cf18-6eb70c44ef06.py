import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 8.0
SLOT_WIDTH = 10.0
SLOT_VERTICAL_DEPTH = 30.0
SLOT_HORIZONTAL_DEPTH = 30.0
CLEARANCE_HOLE_DIAMETER = 6.5
CLEARANCE_HOLE_SPACING = 20.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
RIB_SPACING = 15.0
CHAMFER_SIZE = 1.0

plate = s3d.box("result", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
slot_x = -PLATE_WIDTH / 2 + MOUNT_HOLE_OFFSET + SLOT_WIDTH / 2
horizontal_x = slot_x + SLOT_WIDTH / 2 + SLOT_HORIZONTAL_DEPTH / 2
slot_vertical = s3d.at(s3d.box("vertical slot", SLOT_WIDTH, SLOT_VERTICAL_DEPTH, PLATE_THICKNESS * 3), x=slot_x, y=0, z=-PLATE_THICKNESS)
slot_horizontal = s3d.at(s3d.box("horizontal slot", SLOT_HORIZONTAL_DEPTH, SLOT_WIDTH, PLATE_THICKNESS * 3), x=horizontal_x, y=SLOT_VERTICAL_DEPTH / 2, z=-PLATE_THICKNESS)
s3d.cut(plate, slot_vertical, slot_horizontal)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(3, 1, CLEARANCE_HOLE_SPACING))
mount_x = PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[s3d.Frame((-mount_x, 0, 0)), s3d.Frame((mount_x, 0, 0))])
rib_count = int((PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET) // RIB_SPACING) + 1
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING), z=PLATE_THICKNESS)
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")