import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 6.5
CBORE_DEPTH = 3.5
HOLE_OFFSET_RADIUS = 25.0
OUTER_FILLET_RADIUS = 2.0
BOSS_CHAMFER = 0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
s3d.fillet(plate, OUTER_FILLET_RADIUS, edges="top")
s3d.at(plate, x=7.5)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=-32.5, z=PLATE_THICKNESS)
s3d.chamfer(boss, BOSS_CHAMFER, edges="top")
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET_RADIUS).move(x=-32.5))