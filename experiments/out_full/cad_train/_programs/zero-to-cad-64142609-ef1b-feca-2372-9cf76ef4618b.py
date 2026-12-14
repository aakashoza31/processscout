import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 5.0
SHAFT_DIAMETER = 12.0
SHAFT_LENGTH = 60.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 8.0
RIB_HEIGHT = 1.5
RIB_WIDTH = 8.0
RIB_SPACING = 15.0

plate = s3d.box("Part", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
shaft_straight = s3d.cylinder("shaft", SHAFT_DIAMETER, SHAFT_LENGTH - CHAMFER_DISTANCE)
shaft_straight = s3d.at(shaft_straight, z=PLATE_THICKNESS)
shaft_tip = s3d.cone("shaft bevel", SHAFT_DIAMETER, CHAMFER_DISTANCE, d2=SHAFT_DIAMETER - 2 * CHAMFER_DISTANCE)
shaft_tip = s3d.at(shaft_tip, z=PLATE_THICKNESS + SHAFT_LENGTH - CHAMFER_DISTANCE)
s3d.join(shaft_straight, shaft_tip)
s3d.join(plate, shaft_straight)
rib_count = int((PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET) // RIB_SPACING) + 1
rib_positions = [MOUNT_HOLE_OFFSET + i * RIB_SPACING for i in range(rib_count)]
rib_length = PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET
ribs = [s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=x - PLATE_LENGTH / 2, z=PLATE_THICKNESS) for x in rib_positions]
s3d.join(plate, ribs)
hole_x = PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET
hole_y = PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[(hole_x, hole_y), (-hole_x, hole_y), (-hole_x, -hole_y), (hole_x, -hole_y)])