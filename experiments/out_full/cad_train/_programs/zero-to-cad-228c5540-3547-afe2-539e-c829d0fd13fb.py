import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0
ISLAND_RADIUS = 15.0
ISLAND_HEIGHT = 4.0
FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
RIB_SPACING = 20.0
POCKET_MARGIN = 5.0
POCKET_DEPTH = 2.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIA, on=(MOUNT_HOLE_OFFSET, MOUNT_HOLE_OFFSET))
island = s3d.at(s3d.cylinder("Island", ISLAND_RADIUS * 2, ISLAND_HEIGHT - POCKET_DEPTH), z=PLATE_THICKNESS)
s3d.join(plate, island)
rib_length = PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET
ribs = s3d.at(s3d.box("Underside rib", RIB_WIDTH, rib_length, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(plate, ribs)
s3d.soften(plate, FILLET_RADIUS, angle=30)
s3d.at(plate, z=RIB_HEIGHT)