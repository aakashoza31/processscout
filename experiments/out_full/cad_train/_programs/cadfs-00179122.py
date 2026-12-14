import sand3d as s3d

PLATE_SIDE = 254.0
PLATE_DEPTH = 12.7
BOSS_DIAMETER = 12.7
BOSS_HEIGHT = 25.4

plate = s3d.box("Plate", PLATE_SIDE, PLATE_SIDE, PLATE_DEPTH)
bosses = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), on=[s3d.Frame((-38.1, 0, PLATE_DEPTH)), s3d.Frame((63.5, 0, PLATE_DEPTH))])
s3d.join(plate, bosses)