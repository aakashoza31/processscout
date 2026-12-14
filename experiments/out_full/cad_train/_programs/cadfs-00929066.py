import sand3d as s3d

PLATE_HALF_WIDTH = 12.25
PLATE_HALF_HEIGHT = 18.75
PLATE_THICKNESS = 1.0
CORNER_RADIUS = 3.0
BOSS_OFFSET_Y = 14.25
BOSS_RADIUS = 1.9
HOLE_RADIUS = 0.9
CENTER_HOLE_RADIUS = 7.0
BOSS_HEIGHT = 5.0
BOSS_CHAMFER = 2.0

plate = s3d.extrude("Plate", s3d.rect(2 * PLATE_HALF_WIDTH, 2 * PLATE_HALF_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
# Each boss has a 3 mm straight wall and a steep conical crown; fuse all four before drilling.
boss_base = s3d.cylinder("Boss base", 2 * BOSS_RADIUS, BOSS_HEIGHT - BOSS_CHAMFER)
boss_crown = s3d.at(s3d.cone("Boss crown", 2 * BOSS_RADIUS, BOSS_CHAMFER, d2=0.1), z=BOSS_HEIGHT - BOSS_CHAMFER)
boss = s3d.join(boss_base, boss_crown)
bosses = s3d.at(boss, on=s3d.grid(2, 2, 2 * PLATE_HALF_WIDTH, 2 * BOSS_OFFSET_Y), z=PLATE_THICKNESS)
plate = s3d.join(plate, bosses)
s3d.hole(plate, 2 * HOLE_RADIUS, depth=PLATE_THICKNESS + BOSS_HEIGHT, on=s3d.grid(2, 2, 2 * PLATE_HALF_WIDTH, 2 * BOSS_OFFSET_Y))
s3d.hole(plate, 2 * CENTER_HOLE_RADIUS)