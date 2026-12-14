import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
WALL_THICKNESS = 1.0
CENTRAL_HOLE_DIA = 30.0
MOUNT_HOLE_DIA = 5.0
MOUNT_EDGE_DISTANCE = 10.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 10.0
RIB_SPACING = 20.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.shell(plate, WALL_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIA)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNT_EDGE_DISTANCE, 2 * MOUNT_EDGE_DISTANCE))
rib = s3d.box("Rib", RIB_WIDTH, PLATE_WIDTH - 2 * MOUNT_EDGE_DISTANCE, RIB_HEIGHT)
ribs = [s3d.at(s3d.copy(rib), x=-2 * RIB_SPACING), s3d.at(s3d.copy(rib), x=-RIB_SPACING), s3d.at(s3d.copy(rib), x=0), s3d.at(rib, x=RIB_SPACING)]
s3d.join(plate, ribs)