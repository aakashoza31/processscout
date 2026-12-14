import sand3d as s3d

PLATE_LENGTH = 103.759
PLATE_WIDTH = 20.0
PLATE_THICKNESS = 2.0
HOLE_RADIUS = 2.54
BOSS_RADIUS = 5.4
BOSS_HEIGHT = 1.5
HOLE_SPACING = 35.56
FIRST_HOLE_X = 16.383
HOLE_COUNT = 3
HOLE_Y = PLATE_WIDTH / 2.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
frames = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=FIRST_HOLE_X + HOLE_SPACING - PLATE_LENGTH / 2.0, y=HOLE_Y - PLATE_WIDTH / 2.0)
bosses = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), on=frames, z=PLATE_THICKNESS)
s3d.join(plate, bosses)
s3d.hole(plate, 2 * HOLE_RADIUS, on=frames)