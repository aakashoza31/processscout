import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_HEIGHT = 80.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 2.0
SEAL_DIAMETER = 22.0
SEAL_DEPTH = 0.8
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 12.0
MARGIN = 5.0
CHAMFER_SIZE = 0.8

plate = s3d.extrude("Plate", s3d.poly([(-49.2, -40), (49.2, -40), (50, -39.2), (50, 39.2), (49.2, 40), (-49.2, 40), (-50, 39.2), (-50, -39.2)]), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(7, 5, HOLE_SPACING_X, HOLE_SPACING_Y, stagger=True).move(x=-9, y=-11))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, SEAL_DIAMETER, depth=SEAL_DEPTH, on=(0, 0, PLATE_THICKNESS + BOSS_HEIGHT))