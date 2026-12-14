import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
BOSS_DIAMETER = 20.0
BOSS_DEPTH = 5.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIA = 8.0
MOUNT_HOLE_OFFSET = 15.0
PIN_HOLE_DIA = 6.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 5.0
RIB_SPACING = 12.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 40.0
RELIEF_WIDTH = 12.0
RELIEF_DEPTH = 4.0
COUNTERBORE_DIA = 12.0
COUNTERBORE_DEPTH = 2.0
SMALL_HOLE_DIA = 3.0
SMALL_HOLE_SPACING = 10.0
SIDE_POCKET_WIDTH = 15.0
SIDE_POCKET_DEPTH = ARM_THICKNESS / 2

arm = s3d.extrude("arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), ARM_THICKNESS)
s3d.chamfer(arm, CHAMFER_DISTANCE, edges="all", angle=30)
s3d.hole(arm, PIN_HOLE_DIA)
mount_x = ARM_LENGTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(arm, MOUNT_HOLE_DIA, on=(mount_x, 0))
s3d.hole(arm, MOUNT_HOLE_DIA, on=(mount_x, 0), depth=COUNTERBORE_DEPTH, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))
s3d.pocket(arm, s3d.circle(BOSS_DIAMETER), depth=BOSS_DEPTH, on=arm.face("top"))
s3d.cut(arm, s3d.at(s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), ARM_THICKNESS), z=0))
s3d.pocket(arm, s3d.rect(RELIEF_WIDTH, RELIEF_WIDTH), depth=RELIEF_DEPTH, on=arm.face("bottom"))
side_tool = s3d.extrude("side pocket cutter", s3d.rect(SIDE_POCKET_WIDTH, SIDE_POCKET_DEPTH), ARM_THICKNESS)
s3d.cut(arm, s3d.at(side_tool, x=20, y=15, z=0))
small_frames = s3d.grid(6, 1, SMALL_HOLE_SPACING).move(x=-25, y=-10)
s3d.hole(arm, SMALL_HOLE_DIA, on=small_frames)
s3d.hole(arm, SMALL_HOLE_DIA, on=small_frames.move(y=20))