import sand3d as s3d

PLATE_WIDTH = 133.35
PLATE_DEPTH = 133.35
CORNER_RADIUS = 6.35
HOLE_DIAMETER = 6.35
PLATE_THICKNESS = 12.7
BOSS_DIAMETER = 63.5
BOSS_DEPTH = 25.4

plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=CORNER_RADIUS), PLATE_THICKNESS), z=BOSS_DEPTH)
boss = s3d.cylinder("Circular addition", BOSS_DIAMETER, BOSS_DEPTH)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 120.65, 120.65))