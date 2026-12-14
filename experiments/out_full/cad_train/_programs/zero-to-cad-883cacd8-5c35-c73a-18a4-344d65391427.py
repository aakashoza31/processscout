import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 8.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_OFFSET = 10.0
KEYWAY_WIDTH = 12.0
KEYWAY_OFFSET_FROM_LEFT = 30.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 4.0
RIB_SPACING = 15.0
FILLET_RADIUS = 0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_OFFSET, PLATE_WIDTH - 2 * MOUNT_OFFSET))
keyway_center_x = KEYWAY_OFFSET_FROM_LEFT + KEYWAY_WIDTH / 2 - PLATE_LENGTH / 2
keyway = s3d.at(s3d.box("Keyway", KEYWAY_WIDTH, PLATE_WIDTH + 2 * CHAMFER_SIZE, 2 * PLATE_THICKNESS), x=keyway_center_x, z=-PLATE_THICKNESS / 2)
s3d.cut(plate, keyway)
vertical_ribs = s3d.at(s3d.box("Vertical ribs", RIB_THICKNESS, PLATE_WIDTH, RIB_HEIGHT), on=s3d.grid(7, 1, RIB_SPACING).move(x=RIB_SPACING / 6))
horizontal_ribs = s3d.at(s3d.box("Horizontal ribs", PLATE_LENGTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(1, 5, 0, RIB_SPACING))
s3d.join(plate, vertical_ribs, horizontal_ribs)
s3d.fillet(plate, FILLET_RADIUS, edges="top")