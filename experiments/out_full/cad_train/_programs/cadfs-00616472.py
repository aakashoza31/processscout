import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_HEIGHT = 140.0
PLATE_DEPTH = 8.0
SLOT_WIDTH = 13.5
SLOT_HEIGHT = 3.0
SLOT_DEPTH = 1.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 1.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
plate = s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=SLOT_DEPTH, on=s3d.Frame((2.959, 57.5, PLATE_DEPTH)))
boss = s3d.at(s3d.cylinder("Circular boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=-31.938, y=57.4174, z=PLATE_DEPTH)
s3d.join(plate, boss)