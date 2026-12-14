import sand3d as s3d

WIDTH = 70.0
DEPTH = 40.0
THICKNESS = 10.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 30.0
FILLET_RADIUS = 2.0
CAVITY_DEPTH = 4.0
CAVITY_WIDTH = 30.0
CAVITY_LENGTH = 45.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 20.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 6.0

plate = s3d.box("ZSpacer", WIDTH, DEPTH, THICKNESS)
# Slot opens through the right-hand side, with its top and bottom beyond the plate.
slot = s3d.at(s3d.box("side slot tool", SLOT_WIDTH, DEPTH, SLOT_HEIGHT), x=WIDTH / 2 - SLOT_WIDTH / 2)
s3d.cut(plate, slot)
# The cavity is 45 mm long, so it opens through the front and rear edges of the 40 mm plate.
cavity = s3d.at(s3d.box("cavity tool", CAVITY_WIDTH, CAVITY_LENGTH, CAVITY_DEPTH), z=THICKNESS - CAVITY_DEPTH)
s3d.cut(plate, cavity)
# Holes continue from the cavity floor down through the bottom.
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING), depth=THICKNESS - CAVITY_DEPTH)
rib = s3d.box("central rib", RIB_THICKNESS, DEPTH, RIB_HEIGHT)
s3d.join(plate, rib)
s3d.fillet(plate, FILLET_RADIUS, edges="all")