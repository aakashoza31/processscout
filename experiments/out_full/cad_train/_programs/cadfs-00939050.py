import sand3d as s3d

PLATE_RADIUS = 9.95
NOTCH_RADIUS = 2.5
PLATE_THICKNESS = 2.0
BOSS_RADIUS = 6.35
BOSS_HEIGHT = 5.0
CROWN_FILLET_RADIUS = 5.08
SKETCH_OFFSET = 25.4
NOTCH_COUNT = 6

plate = s3d.cylinder("Plate", 2 * PLATE_RADIUS, PLATE_THICKNESS)
s3d.hole(plate, 2 * NOTCH_RADIUS, on=s3d.ring(NOTCH_COUNT, PLATE_RADIUS))
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.fillet(plate, CROWN_FILLET_RADIUS, edges="top")