import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_THICKNESS = 10.0
SLOT_LENGTH = 60.0
SLOT_WIDTH = 20.0
BOSS_LENGTH = 50.0
BOSS_WIDTH = 15.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_ALONG = 15.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 8.0
RIB_SPACING = 12.0

boss_offset = BLOCK_WIDTH / 2 + BOSS_WIDTH / 2
part = s3d.extrude("Part", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_THICKNESS)
boss = s3d.extrude("Boss", s3d.rect(BOSS_LENGTH, BOSS_WIDTH), BLOCK_THICKNESS)
bosses = s3d.at(boss, on=[s3d.Frame((0, -boss_offset, 0)), s3d.Frame((0, boss_offset, 0))])
s3d.join(part, bosses)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_ALONG, 2 * boss_offset))
slot = s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, BLOCK_THICKNESS + 2 * RIB_HEIGHT)
s3d.cut(part, s3d.at(slot, z=-RIB_HEIGHT))
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, BLOCK_WIDTH + 2 * BOSS_WIDTH), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(7, 1, RIB_SPACING), z=0)
s3d.join(part, ribs)
s3d.chamfer(part, CHAMFER_DISTANCE)
s3d.at(part, z=RIB_HEIGHT)