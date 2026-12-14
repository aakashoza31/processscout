import sand3d as s3d

ANCHOR_PLATE_WIDTH = 50.0
ANCHOR_PLATE_HEIGHT = 30.0
ANCHOR_PLATE_THICKNESS = 4.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 6.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 12.0

plate = s3d.extrude("anchor plate", s3d.rect(ANCHOR_PLATE_WIDTH, ANCHOR_PLATE_HEIGHT), ANCHOR_PLATE_THICKNESS)
boss_offset_x = ANCHOR_PLATE_WIDTH / 2 - 8.0
boss_offset_y = ANCHOR_PLATE_HEIGHT / 2 - 8.0
bosses = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), on=s3d.grid(2, 2, 2 * boss_offset_x, 2 * boss_offset_y))
s3d.join(plate, bosses)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))