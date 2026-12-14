import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 50.0
SLOT_OFFSET_FROM_END = 10.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
CENTRAL_HOLE_DIA = 6.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_SPACING = 20.0

arm = s3d.box("arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.chamfer(arm, CHAMFER_DISTANCE, edges="side")
slot_x = ARM_LENGTH / 2 - SLOT_OFFSET_FROM_END - SLOT_LENGTH / 2
s3d.hole(arm, CENTRAL_HOLE_DIA)
s3d.pocket(arm, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=ARM_THICKNESS, on=arm.face("top").move(x=slot_x))
s3d.hole(arm, MOUNT_HOLE_DIA, on=[(0, -MOUNT_SPACING / 2), (0, MOUNT_SPACING / 2)])
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=ARM_THICKNESS)
s3d.join(arm, boss)