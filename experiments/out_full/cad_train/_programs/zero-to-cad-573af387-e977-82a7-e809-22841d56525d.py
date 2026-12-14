import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 6.0
CAVITY_DEPTH = 3.0
CAVITY_WIDTH = 40.0
CAVITY_HEIGHT = 30.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
BOSS_SPACING = 25.0
HOLE_DIAMETER = 6.0

plate = s3d.extrude("plate", s3d.polygon(6, OUTER_DIAMETER), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(CAVITY_WIDTH, CAVITY_HEIGHT), depth=CAVITY_DEPTH, on=plate.face("top"))
boss_frames = s3d.grid(2, 3, BOSS_SPACING, BOSS_SPACING)
bosses = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), on=boss_frames)
s3d.join(plate, bosses)
s3d.hole(plate, HOLE_DIAMETER, on=boss_frames)
