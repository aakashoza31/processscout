import sand3d as s3d

ARM_LENGTH = 60.0
ARM_WIDTH = 20.0
THICKNESS = 15.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 15.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = ARM_LENGTH - ARM_WIDTH / 2 - 5.0
CHAMFER_DIST = 2.0

cross = s3d.extrude("cross", s3d.rect(ARM_WIDTH, ARM_LENGTH), THICKNESS)
other_arm = s3d.extrude("cross arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), THICKNESS)
s3d.join(cross, other_arm)
s3d.chamfer(cross, CHAMFER_DIST, edges="side")
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=THICKNESS)
s3d.join(cross, boss)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BOSS_HEIGHT)
centres = ARM_WIDTH / 2 + SLOT_LENGTH / 2
frames = [s3d.Frame((0, centres, THICKNESS)), s3d.Frame((0, -centres, THICKNESS)), s3d.Frame((centres, 0, THICKNESS)).turn(rz=90), s3d.Frame((-centres, 0, THICKNESS)).turn(rz=90)]
s3d.cut(cross, s3d.at(slot, on=frames))