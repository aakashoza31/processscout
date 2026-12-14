import sand3d as s3d

PLATE_LENGTH = 30.0
PLATE_WIDTH = 20.0
PLATE_THICKNESS = 4.0
HOLE_X = 7.0
HOLE_RADIUS = 2.6
SLOT_WIDTH = 1.5
SLOT_HEIGHT = 6.5
BOSS_LENGTH = 4.0
BOSS_WIDTH = 6.0
BOSS_HEIGHT = 4.0
BOSS_X = -13.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
boss = s3d.at(s3d.box("Boss", BOSS_LENGTH, BOSS_WIDTH, BOSS_HEIGHT), x=BOSS_X, z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_X, 0))
slots = s3d.at(s3d.extrude("Slot", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), PLATE_THICKNESS), on=s3d.grid(2, 1, 6.0).move(x=-4.0), z=0)
s3d.cut(plate, slots)