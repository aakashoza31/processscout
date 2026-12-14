import sand3d as s3d

BASE_DIAMETER = 80.0
BASE_THICKNESS = 10.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 12.0
SLOT_COUNT = 6
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
CHAMFER = 1.0

base = s3d.extrude("Base", s3d.polygon(8, BASE_DIAMETER), BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
slots = s3d.extrude("Slot cutters", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BASE_THICKNESS + BOSS_HEIGHT + BASE_THICKNESS + BOSS_HEIGHT)
slots = s3d.at(slots, z=0, on=s3d.ring(SLOT_COUNT, BASE_DIAMETER / 2 - SLOT_WIDTH / 2))
s3d.cut(base, slots)
s3d.chamfer(base, CHAMFER, edges="bottom")