import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
HOLE_DIAMETER = 8.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 5.0
RIB_HEIGHT = ARM_WIDTH - 4.0
RIB_DEPTH = 3.0
RIB_SPACING = 15.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 10.0
POCKET_DEPTH = 6.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 5.0

base = s3d.extrude("Base", s3d.rect(ARM_LENGTH, ARM_WIDTH, chamfer=CHAMFER_DISTANCE), ARM_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=ARM_THICKNESS)
s3d.fillet(boss, FILLET_RADIUS, edges="top bottom")
s3d.join(base, boss)

rib_count = int((ARM_LENGTH - 2 * MOUNT_HOLE_OFFSET) / RIB_SPACING)
ribs = s3d.at(s3d.box("Rib pocket", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), on=s3d.grid(rib_count, 1, RIB_SPACING), z=ARM_THICKNESS + BOSS_HEIGHT - RIB_DEPTH)
s3d.cut(base, ribs)

s3d.hole(base, HOLE_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-ARM_LENGTH / 2 + MOUNT_HOLE_OFFSET, 0), (ARM_LENGTH / 2 - MOUNT_HOLE_OFFSET, 0)])

pocket_tool = s3d.box("Underside pocket", ARM_WIDTH - 4, ARM_LENGTH - 20, POCKET_DEPTH)
s3d.cut(base, pocket_tool)
slot_tool = s3d.at(s3d.box("Top slot", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH), z=ARM_THICKNESS + BOSS_HEIGHT - SLOT_DEPTH)
s3d.cut(base, slot_tool)