import sand3d as s3d

CORE_SIZE = 20
ARM_LENGTH = 30
ARM_WIDTH = 12
FILLET_RADIUS = 2
CHAMFER_DIST = 1
HOLE_DIA = 5
POCKET_DEPTH = 5
POCKET_WIDTH = 10
POCKET_HEIGHT = 10

BAR_LENGTH = CORE_SIZE + 2 * ARM_LENGTH
CORE_BASE = BAR_LENGTH / 2 - CORE_SIZE / 2
ARM_BASE = BAR_LENGTH / 2 - ARM_WIDTH / 2

core = s3d.at(s3d.box("core", CORE_SIZE, CORE_SIZE, CORE_SIZE), z=CORE_BASE)
bar_x = s3d.at(s3d.box("bar x", BAR_LENGTH, ARM_WIDTH, ARM_WIDTH), z=ARM_BASE)
bar_y = s3d.at(s3d.box("bar y", ARM_WIDTH, BAR_LENGTH, ARM_WIDTH), z=ARM_BASE)
bar_z = s3d.box("bar z", ARM_WIDTH, ARM_WIDTH, BAR_LENGTH)
s3d.join(core, bar_x, bar_y, bar_z)
s3d.chamfer(core, CHAMFER_DIST, angle=1)
s3d.hole(core, HOLE_DIA, on=s3d.Frame((0, 0, BAR_LENGTH / 2), normal=(1, 0, 0)))
s3d.hole(core, HOLE_DIA, on=s3d.Frame((0, 0, BAR_LENGTH / 2), normal=(0, 1, 0)))
s3d.hole(core, HOLE_DIA, on=s3d.Frame((0, 0, BAR_LENGTH / 2)))
s3d.pocket(core, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=core.face("top"))