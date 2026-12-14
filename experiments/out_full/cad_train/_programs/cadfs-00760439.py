import sand3d as s3d

PLATE_THICKNESS = 25.4
BOSS_HEIGHT = 25.4
BOSS_RADIUS = 24.34

# Six vertices of the plate's source sketch outline, rounded to 0.01 mm.
OUTLINE = [(-71.36, -7.25), (-41.96, 58.17), (29.40, 65.42), (71.36, 7.25), (41.96, -58.17), (-29.40, -65.42)]

plate = s3d.extrude("plate", s3d.poly(OUTLINE), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)