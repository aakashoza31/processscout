import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 6.0
HOLE_DIAMETER = 10.0
HOLE_PATTERN_RADIUS = 30.0
CHAMFER_DISTANCE = 0.8
FILLET_RADIUS = 0.5
INNER_CUT_DIAMETER = 20.0

plate = s3d.extrude("base_plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.hole(plate, INNER_CUT_DIAMETER)
boss = s3d.at(s3d.extrude("boss", s3d.circle(BOSS_DIAMETER), BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(6, HOLE_PATTERN_RADIUS))
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=20)
