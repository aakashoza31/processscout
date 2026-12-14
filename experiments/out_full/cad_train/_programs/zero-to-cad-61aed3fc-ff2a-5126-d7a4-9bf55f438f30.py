import sand3d as s3d

TAB_WIDTH = 60.0
TAB_LENGTH = 80.0
TAB_THICKNESS = 10.0
CUTOUT_WIDTH = 30.0
CUTOUT_LENGTH = 20.0
PIN_DIAMETER = 8.0
CHAMFER_SIZE = 1.5
RIB_WIDTH = 5.0
RIB_LENGTH = 40.0
RIB_HEIGHT = 4.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 15.0
POCKET_DEPTH = 4.0
POCKET_WIDTH = 20.0
POCKET_LENGTH = 30.0

plate = s3d.extrude("Tab", s3d.rect(TAB_WIDTH, TAB_LENGTH, chamfer=CHAMFER_SIZE), TAB_THICKNESS)
s3d.pocket(plate, s3d.rect(CUTOUT_WIDTH, CUTOUT_LENGTH, chamfer=CHAMFER_SIZE), depth=TAB_THICKNESS, on=plate.face("top"))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=s3d.grid(1, 2, 0, TAB_LENGTH - RIB_WIDTH))
s3d.join(plate, ribs)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(1, 2, 0, TAB_LENGTH - 2 * MOUNT_HOLE_OFFSET))
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=plate.face("bottom"))