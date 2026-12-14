import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
RIB_WIDTH = 30.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 10.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 2.0
CHAMFER_DIST = 0.5
BOSS_DIAMETER = 6.0
POCKET_DEPTH = 4.0
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 10.0

base = s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=ARM_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=[(-ARM_LENGTH / 2 + HOLE_OFFSET, 0), (ARM_LENGTH / 2 - HOLE_OFFSET, 0)])
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=base.face("top"))
slot_y = ARM_WIDTH / 2 - SLOT_WIDTH / 2 - 2
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, SLOT_DEPTH, ARM_THICKNESS), x=0, y=slot_y)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_DIST, edges="top")