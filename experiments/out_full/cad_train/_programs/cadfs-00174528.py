import sand3d as s3d

PLATE_WIDTH = 150
PLATE_DEPTH = 25
BOSS_OFFSET = 50
BOSS_RADIUS = 2.5
BOSS_DEPTH = 10

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_WIDTH, PLATE_DEPTH)
bosses = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), on=s3d.grid(2, 1, 2 * BOSS_OFFSET), z=PLATE_DEPTH)
s3d.join(plate, bosses)