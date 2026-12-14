import sand3d as s3d

LEVER_LENGTH = 80.0
LEVER_WIDTH = 30.0
PLATE_THICKNESS = 8.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 12.0
WIRING_HOLE_WIDTH = 10.0
WIRING_HOLE_HEIGHT = 4.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 4.0
CHAMFER_SIZE = 0.5

base = s3d.extrude("Lever", s3d.rect(LEVER_LENGTH, LEVER_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, boss)
slot = s3d.extrude("WiringSlot", s3d.rect(WIRING_HOLE_WIDTH, WIRING_HOLE_HEIGHT, chamfer=CHAMFER_SIZE), PLATE_THICKNESS + BOSS_HEIGHT + 2 * CHAMFER_SIZE)
slot = s3d.at(slot, z=-CHAMFER_SIZE)
s3d.cut(base, slot)
rib = s3d.extrude("Rib", s3d.rect(RIB_LENGTH, RIB_THICKNESS, chamfer=CHAMFER_SIZE), RIB_HEIGHT)
rib = s3d.at(rib, y=-LEVER_WIDTH / 2 - RIB_THICKNESS / 2, z=(PLATE_THICKNESS - RIB_HEIGHT) / 2)
s3d.join(base, rib)