import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_HEIGHT = 8.0
CHAMFER = 1.0
NOTCH_WIDTH = 20.0
NOTCH_DEPTH = 10.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 10.0
RIB_OUTER_RADIUS = 30.0
RIB_INNER_RADIUS = 18.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 8

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_HEIGHT)
s3d.chamfer(plate, CHAMFER, edges="bottom")
notch = s3d.at(s3d.box("Notch cutter", NOTCH_WIDTH, NOTCH_DEPTH, PLATE_HEIGHT), x=PLATE_WIDTH / 2 - NOTCH_WIDTH / 2, y=-PLATE_DEPTH / 2 + NOTCH_DEPTH / 2)
s3d.cut(plate, notch)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=0)
s3d.join(plate, boss)
rib = s3d.tube("Annular rib", RIB_OUTER_RADIUS * 2, RIB_INNER_RADIUS * 2, RIB_HEIGHT)
holes = s3d.ring(HOLE_COUNT, RIB_OUTER_RADIUS - RIB_THICKNESS / 2)
s3d.hole(rib, HOLE_DIAMETER, on=holes)
s3d.join(plate, rib)