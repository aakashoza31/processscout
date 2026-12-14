import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 50.0
SLOT_DEPTH = 4.0
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
RIB_WIDTH = 6.0
RIB_SPACING = 15.0
RIB_HEIGHT = 3.0
RIB_MARGIN = 10.0
NOTCH_WIDTH = 8.0
NOTCH_HEIGHT = 4.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH, on=plate.face("top"))
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_WIDTH), RIB_HEIGHT)
s3d.chamfer(rib, CHAMFER_DIST, edges="top")
ribs = s3d.at(rib, on=s3d.grid(1, 3, 0, RIB_SPACING).move(y=-RIB_SPACING / 3), z=PLATE_THICKNESS)
s3d.join(plate, ribs)