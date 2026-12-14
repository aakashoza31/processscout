import sand3d as s3d
TOTAL_WIDTH = 80.0
TOTAL_HEIGHT = 50.0
THICKNESS = 15.0
POCKET_WIDTH = 60.0
POCKET_HEIGHT = 30.0
POCKET_DEPTH = 5.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_LENGTH = 30.0
VENT_DEPTH = 6.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 35.0
CHAMFER = 0.8

body = s3d.box("NetworkSwitchHousing", TOTAL_WIDTH, TOTAL_HEIGHT, THICKNESS)
s3d.chamfer(body, CHAMFER, angle=1)
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=body.face("top"))
vent = s3d.extrude("vent cutter", s3d.rect(VENT_DEPTH + 2 * CHAMFER, VENT_SLOT_WIDTH), VENT_SLOT_LENGTH, both=True)
s3d.cut(body, s3d.at(vent, x=TOTAL_WIDTH / 2 - VENT_DEPTH / 2 + CHAMFER), s3d.at(s3d.copy(vent), x=-TOTAL_WIDTH / 2 + VENT_DEPTH / 2 - CHAMFER))
s3d.hole(body, MOUNT_HOLE_DIA, on=[(0, -MOUNT_HOLE_SPACING / 2), (0, MOUNT_HOLE_SPACING / 2)])
s3d.hole(body, MOUNT_HOLE_DIA * 2, depth=2 * CHAMFER, on=[(0, -MOUNT_HOLE_SPACING / 2), (0, MOUNT_HOLE_SPACING / 2)])