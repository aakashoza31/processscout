import sand3d as s3d

OUTER_RADIUS = 13.0
BOTTOM_Y = -13.5
BOTTOM_HALF_WIDTH = 10.0
PLATE_DEPTH = 2.5
BOSS_RADIUS = 3.5
HOLE_RADIUS = 3.0
BOSS_DEPTH = 13.0
START_ANGLE = 345.83
END_ANGLE = 554.17

plate = s3d.extrude("Plate", s3d.poly([s3d.arc(r=OUTER_RADIUS, start=START_ANGLE, end=END_ANGLE), (-BOTTOM_HALF_WIDTH, BOTTOM_Y), (BOTTOM_HALF_WIDTH, BOTTOM_Y)]), PLATE_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), z=PLATE_DEPTH)
s3d.join(plate, boss)
s3d.hole(plate, 2 * HOLE_RADIUS)
