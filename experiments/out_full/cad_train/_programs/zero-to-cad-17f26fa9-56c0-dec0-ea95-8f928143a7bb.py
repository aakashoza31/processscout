import sand3d as s3d

PLATE_WIDTH = 80
PLATE_DEPTH = 80
PLATE_THICKNESS = 5
BOSS_DIAMETER = 30
BOSS_HEIGHT = 9

plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
boss = s3d.at(s3d.extrude("boss", s3d.polygon(6, BOSS_DIAMETER), BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)