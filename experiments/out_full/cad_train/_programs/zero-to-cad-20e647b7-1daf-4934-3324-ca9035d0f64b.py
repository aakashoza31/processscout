import sand3d as s3d

PLATE_LENGTH = 70.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 10.0
WALL_THICKNESS = 2.0
CENTRAL_RIB_LENGTH = 30.0
RIB_WIDTH = 8.0
PERIPHERAL_RIB_LENGTH = 20.0
PERIPHERAL_RIB_OFFSET = 5.0
HOLE_DIAMETER = 10.0
HOLE_FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 8.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
cavity = s3d.at(s3d.box("cavity", PLATE_LENGTH - 2 * WALL_THICKNESS, PLATE_WIDTH - 2 * WALL_THICKNESS, PLATE_THICKNESS + WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(plate, cavity)
central_rib = s3d.at(s3d.box("central rib", CENTRAL_RIB_LENGTH, RIB_WIDTH, PLATE_THICKNESS), z=0)
peripheral_x = PLATE_LENGTH / 2 - PERIPHERAL_RIB_LENGTH / 2 - PERIPHERAL_RIB_OFFSET
peripheral_y = PLATE_WIDTH / 2 - RIB_WIDTH / 2 - PERIPHERAL_RIB_OFFSET
peripheral_ribs = s3d.at(s3d.box("peripheral rib", PERIPHERAL_RIB_LENGTH, RIB_WIDTH, PLATE_THICKNESS), on=s3d.grid(2, 2, 2 * peripheral_x, 2 * peripheral_y))
s3d.join(plate, central_rib, peripheral_ribs)
s3d.hole(plate, HOLE_DIAMETER)
mount_x = PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET
mount_y = PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y))
s3d.fillet(plate, HOLE_FILLET_RADIUS, edges="top")