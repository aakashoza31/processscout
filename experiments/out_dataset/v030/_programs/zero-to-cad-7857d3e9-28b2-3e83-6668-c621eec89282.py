import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
VERTICAL_LEG_LENGTH = 40.0
SLOT_WIDTH = 6.0
HOLE_DIA = 8.0
HOLE_SPACING = 20.0
BOSS_DIA = 20.0
BOSS_HEIGHT = ARM_THICKNESS + 5.0
BOSS_THREAD_DIA = 8.5
CHAMFER = 1.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 5.0

part = s3d.at(s3d.box("horizontal arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS), x=-17.5, y=-22.5)
leg = s3d.at(s3d.box("vertical leg", ARM_WIDTH, VERTICAL_LEG_LENGTH, ARM_THICKNESS), x=32.5, y=7.5)
s3d.join(part, leg)
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, ARM_THICKNESS), 2*ARM_THICKNESS), x=-17.5, y=-22.5, z=-ARM_THICKNESS)
s3d.cut(part, slot)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), x=47.5, y=27.5)
s3d.join(part, boss)
s3d.hole(part, BOSS_THREAD_DIA, on=[s3d.Frame((47.5, 27.5, 0))])
rib = s3d.at(s3d.box("rib", ARM_WIDTH, RIB_WIDTH, RIB_HEIGHT), x=32.5, y=7.5)
s3d.join(part, rib)
s3d.chamfer(part, CHAMFER, edges="top")