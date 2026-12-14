import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 70.0
PLATE_THICKNESS = 8.0
BEAD_HEIGHT = 1.5
BEAD_WIDTH = 2.0
CENTRAL_HOLE_DIAMETER = 20.0
CENTRAL_HOLE_DEPTH = PLATE_THICKNESS - 2.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_SPACING_X = 60.0
MOUNT_HOLE_SPACING_Y = 40.0
EDGE_CHAMFER = 0.5
RIB_MARGIN = 10.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0

base_height = PLATE_THICKNESS - BEAD_HEIGHT
plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), base_height), z=RIB_HEIGHT)
bead = s3d.at(s3d.extrude("bead", s3d.rect(PLATE_LENGTH + 2 * BEAD_WIDTH, PLATE_WIDTH + 2 * BEAD_WIDTH, chamfer=EDGE_CHAMFER), BEAD_HEIGHT), z=RIB_HEIGHT + base_height)
rib_x = s3d.extrude("rib_x", s3d.rect(PLATE_LENGTH - 2 * RIB_MARGIN, RIB_WIDTH), RIB_HEIGHT)
rib_y = s3d.extrude("rib_y", s3d.rect(RIB_WIDTH, PLATE_WIDTH - 2 * RIB_MARGIN), RIB_HEIGHT)
s3d.join(plate, bead, rib_x, rib_y)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER, depth=CENTRAL_HOLE_DEPTH, on=plate.face("top"))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))