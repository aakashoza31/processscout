import sand3d as s3d
OVERALL_LENGTH = 80.0
OVERALL_WIDTH = 40.0
THICKNESS = 8.0
FIN_SLOT_LENGTH = 50.0
FIN_SLOT_WIDTH = 12.0
TAB_WIDTH = 12.0
TAB_LENGTH = 30.0
TAB_HEIGHT = 15.0
FILLET_RADIUS = 3.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 6.0
plate = s3d.box("plate", OVERALL_LENGTH, OVERALL_WIDTH, THICKNESS)
tabs = s3d.box("tabs", TAB_HEIGHT, TAB_WIDTH, TAB_LENGTH)
tabs = s3d.at(tabs, x=OVERALL_LENGTH / 2 + TAB_HEIGHT / 2, z=THICKNESS / 2 - TAB_LENGTH / 2)
right = s3d.fillet(s3d.copy(tabs), FILLET_RADIUS)
left = s3d.transform(s3d.copy(tabs), mirror="x")
s3d.join(plate, right, left)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, OVERALL_LENGTH - 2 * MOUNT_HOLE_OFFSET, OVERALL_WIDTH - 2 * MOUNT_HOLE_OFFSET))
s3d.pocket(plate, s3d.rect(FIN_SLOT_LENGTH, FIN_SLOT_WIDTH), depth=THICKNESS + 2 * THICKNESS, on=plate.face("top"))
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")