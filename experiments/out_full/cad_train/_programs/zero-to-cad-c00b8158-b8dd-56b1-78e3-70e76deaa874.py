import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 4.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = 6.0
HOLE_RADIUS = 30.0
NUM_HOLES = 6
OUTER_FILLET_RADIUS = 3.0
BOSS_FILLET_RADIUS = 1.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
RIB_OFFSET = 10.0

plate = s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.fillet(plate, OUTER_FILLET_RADIUS, edges="top bottom")
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.fillet(boss, BOSS_FILLET_RADIUS, edges="top bottom")
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(NUM_HOLES, HOLE_RADIUS))