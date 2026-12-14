import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING_X = 50.0
MOUNT_HOLE_SPACING_Y = 40.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 5.0
RIB_OFFSET = 2.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = -30.0
BORE_LENGTH = 30.0
BORE_TOP_DIA = 12.0
BORE_BOTTOM_DIA = 6.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DIST), PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
slot = s3d.box("slot", SLOT_LENGTH, PLATE_THICKNESS, SLOT_WIDTH)
slot = s3d.at(slot, x=SLOT_OFFSET, y=-PLATE_WIDTH / 2 + PLATE_THICKNESS / 2, z=PLATE_THICKNESS / 2)
s3d.cut(plate, slot)
rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS)
rib_y = s3d.at(s3d.copy(rib), x=0, y=PLATE_WIDTH / 2 - RIB_OFFSET, z=PLATE_THICKNESS)
rib_y2 = s3d.at(s3d.copy(rib), x=0, y=-PLATE_WIDTH / 2 + RIB_OFFSET, z=PLATE_THICKNESS)
rib_x = s3d.at(s3d.copy(rib), x=PLATE_LENGTH / 2 - RIB_OFFSET, y=0, z=PLATE_THICKNESS)
rib_x2 = s3d.at(s3d.copy(rib), x=-PLATE_LENGTH / 2 + RIB_OFFSET, y=0, z=PLATE_THICKNESS)
s3d.join(plate, rib_y, rib_y2, rib_x, rib_x2)
bore = s3d.at(s3d.cone("bore", BORE_TOP_DIA, BORE_LENGTH, d2=BORE_BOTTOM_DIA), z=0)
s3d.cut(plate, bore)