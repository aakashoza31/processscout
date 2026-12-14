import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 5.0
EDGE_CHAMFER = 1.0

plate = s3d.at(s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=RIB_HEIGHT)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET))
ribs = s3d.at(s3d.extrude("Underside ribs", s3d.rect(RIB_WIDTH, RIB_WIDTH), RIB_HEIGHT), on=s3d.grid(5, 4, RIB_SPACING, RIB_SPACING).move(x=-RIB_SPACING / 3))
s3d.join(plate, ribs)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")