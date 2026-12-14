import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_LENGTH = 80.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
BASE_HOLE_RADIUS = 12

plate = s3d.box("plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
s3d.hole(plate, BASE_HOLE_RADIUS * 2)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.chamfer(plate, 0.5, edges="side", angle=45)