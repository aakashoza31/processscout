import sand3d as s3d

LENGTH = 69.85
WIDTH = 25.4
PLATE_THICKNESS = 12.7
END_RADIUS = WIDTH / 2
END_CENTER_X = LENGTH - END_RADIUS
BOSS_RADIUS = 12.7
BOSS_HEIGHT = 31.75
HOLE_RADIUS = 6.42
SLOT_RADIUS = 6.39
SLOT_START_X = 28.575
SLOT_END_X = 50.8

plate = s3d.extrude("Part", s3d.slot(LENGTH, WIDTH), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=END_CENTER_X - LENGTH / 2, y=0, z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_RADIUS * 2, on=(END_CENTER_X - LENGTH / 2, 0), depth=PLATE_THICKNESS + BOSS_HEIGHT)
slot = s3d.extrude("Slot", s3d.slot(SLOT_END_X - SLOT_START_X + 2 * SLOT_RADIUS, 2 * SLOT_RADIUS), PLATE_THICKNESS + 2)
slot = s3d.at(slot, x=(SLOT_START_X + SLOT_END_X) / 2 - LENGTH / 2, y=0, z=-1)
s3d.cut(plate, slot)