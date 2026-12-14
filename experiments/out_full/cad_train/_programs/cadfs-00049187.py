import sand3d as s3d

PLATE_HALF_X = 18.5
PLATE_HALF_Y = 18.02
PLATE_THICKNESS = 2.1
PLATE_CORNER_RADIUS = 5.0
HOLE_RADIUS = 2.0
HOLE_OFFSET_X = 14.5
HOLE_OFFSET_Y = 14.02
BOSS_HALF_X = 5.6
BOSS_HALF_Y = 8.1
BOSS_CORNER_RADIUS = 2.0
BOSS_HEIGHT = 14.1
OPENING_HALF_X = 3.5
OPENING_HALF_Y = 6.0

plate = s3d.extrude("Single closed solid", s3d.rect(2 * PLATE_HALF_X, 2 * PLATE_HALF_Y, r=PLATE_CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
boss = s3d.at(s3d.extrude("boss", s3d.rect(2 * BOSS_HALF_X, 2 * BOSS_HALF_Y, r=BOSS_CORNER_RADIUS), BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
opening = s3d.at(s3d.box("opening", 2 * OPENING_HALF_X, 2 * OPENING_HALF_Y, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.cut(plate, opening)