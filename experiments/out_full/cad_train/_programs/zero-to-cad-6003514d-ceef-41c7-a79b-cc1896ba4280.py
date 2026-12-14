import sand3d as s3d

BORE_DIA = 5.2
COLLAR_OUTER_DIA = 12.0
COLLAR_LENGTH = 20.0
SLOT_WIDTH = 6.2
SLOT_LENGTH = COLLAR_LENGTH * 0.8
FILLET_RADIUS = 0.8
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_SPACING = 8.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 1.0
RIB_LENGTH = COLLAR_LENGTH * 0.6

collar = s3d.cylinder("Collar", COLLAR_OUTER_DIA, COLLAR_LENGTH)
s3d.hole(collar, BORE_DIA)
s3d.hole(collar, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
slot_depth = (COLLAR_OUTER_DIA - BORE_DIA) / 2
slot = s3d.at(s3d.box("Slot", slot_depth, SLOT_WIDTH, SLOT_LENGTH), x=COLLAR_OUTER_DIA / 2 - slot_depth / 2, z=-SLOT_LENGTH / 2)
s3d.cut(collar, slot)
rib = s3d.at(s3d.box("Rib", RIB_HEIGHT, RIB_WIDTH, RIB_LENGTH), y=COLLAR_OUTER_DIA / 2, z=-RIB_LENGTH / 2)
s3d.join(collar, rib)