import sand3d as s3d

SHAFT_BORE_D = 21.0
COLLAR_OUTER_D = 50.0
COLLAR_LENGTH = 20.0
TAP_HOLE_D = 6.5
FILLET_RADIUS = 1.4
CORNER_CHAMFER = 1.0
MOUNT_HOLE_D = 4.0
MOUNT_HOLE_OFFSET = COLLAR_OUTER_D / 2 - 5.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 12.0

collar = s3d.cylinder("Collar", COLLAR_OUTER_D, COLLAR_LENGTH)
s3d.hole(collar, SHAFT_BORE_D)
s3d.fillet(collar, FILLET_RADIUS, edges="top")
s3d.chamfer(collar, CORNER_CHAMFER, edges="bottom")
s3d.hole(collar, MOUNT_HOLE_D, depth=COLLAR_LENGTH + 2, on=s3d.ring(4, MOUNT_HOLE_OFFSET))