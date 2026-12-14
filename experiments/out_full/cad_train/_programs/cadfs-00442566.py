import sand3d as s3d

PLATE_WIDTH = 406.4
PLATE_HEIGHT = 304.8
PLATE_DEPTH = 10.16
BOSS_DIAMETER = 25.4
BOSS_HEIGHT = 12.446

# Boss centers relative to the centered plate, rounded to 0.01 mm from the source centers.
BOSS_CENTERS = [(-55.18, 67.92), (97.22, 67.92), (-182.49, -68.66), (-30.09, -68.66)]

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
bosses = s3d.at(boss, on=[s3d.Frame((x, y, 0)) for x, y in BOSS_CENTERS])
s3d.join(plate, bosses)