import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 3.0
BEVEL_CHAMFER = 0.5
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET_X = 25.0
MOUNT_HOLE_OFFSET_Y = 15.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 2.0

plate = s3d.at(s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=2.0)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH, chamfer=BEVEL_CHAMFER), depth=PLATE_THICKNESS, on=plate.face("top"))
s3d.chamfer(plate, BEVEL_CHAMFER, edges="side")
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET_X, 2 * MOUNT_HOLE_OFFSET_Y))
rib_x = s3d.box("longitudinal rib", RIB_THICKNESS, PLATE_WIDTH - 10.0, RIB_HEIGHT + 0.01)
rib_y = s3d.box("transverse rib", PLATE_LENGTH - 10.0, RIB_THICKNESS, RIB_HEIGHT + 0.01)
s3d.join(plate, rib_x, rib_y)
