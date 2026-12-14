import sand3d as s3d

OUTER_RADIUS = 62.5
PLATE_THICKNESS = 10
PLATE_OFFSET = 25
HOLE_RADIUS = 7
CENTER_HOLE_RADIUS = 10
BOLT_CIRCLE_RADIUS = 50
BOSS_HEIGHT = 25
HOLE_COUNT = 5

plate = s3d.cylinder("Plate", OUTER_RADIUS * 2, PLATE_THICKNESS)
s3d.hole(plate, CENTER_HOLE_RADIUS * 2)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.ring(HOLE_COUNT, BOLT_CIRCLE_RADIUS, start=90))
boss = s3d.at(s3d.cylinder("Raised boss", HOLE_RADIUS * 2, BOSS_HEIGHT), x=0, y=BOLT_CIRCLE_RADIUS)
s3d.join(plate, boss)