import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
NUMBER_OF_HOLES = 8
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 3.0
HOLE_RADIUS = 30.0
FILLET_RADIUS = 1.0
SEGMENT_COUNT = 128
BOOLEAN_CLEARANCE = OUTER_DIAMETER / SEGMENT_COUNT

plate = s3d.extrude("plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
# The cutter begins at the groove floor and rises slightly past the boss top.
groove = s3d.at(s3d.cylinder("groove tool", OUTER_DIAMETER - GROOVE_WIDTH, GROOVE_DEPTH + BOOLEAN_CLEARANCE), z=PLATE_THICKNESS + BOSS_HEIGHT - GROOVE_DEPTH)
s3d.cut(plate, groove)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(NUMBER_OF_HOLES, HOLE_RADIUS).move(z=PLATE_THICKNESS + BOSS_HEIGHT - GROOVE_DEPTH - HOLE_DEPTH))
s3d.fillet(plate, FILLET_RADIUS, edges="all")