import sand3d as s3d

OUTER_DIAMETER = 80.0
FLANGE_RADIUS = 55.0
PULLEY_WIDTH = 20.0
FLANGE_THICKNESS = 4.0
WALL_THICKNESS = 3.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 6.0
SHAFT_BORE_DIAMETER = 12.0
GROOVE1_DIAMETER = 70.0
GROOVE1_DEPTH = 3.0
GROOVE2_DIAMETER = 80.0
GROOVE2_DEPTH = 2.0
MOUNTING_HOLE_DIAMETER = 6.0
MOUNTING_HOLE_RADIUS = 47.5
CHAMFER_SIZE = 1.0

lower_body = s3d.cylinder("pulley", OUTER_DIAMETER, PULLEY_WIDTH - FLANGE_THICKNESS)
flange = s3d.at(s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=PULLEY_WIDTH - FLANGE_THICKNESS)
s3d.join(lower_body, flange)
cavity_depth = PULLEY_WIDTH - WALL_THICKNESS + WALL_THICKNESS
s3d.cut(lower_body, s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, cavity_depth), z=WALL_THICKNESS))
s3d.join(lower_body, s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT))
s3d.chamfer(lower_body, CHAMFER_SIZE, angle=30)
s3d.hole(lower_body, SHAFT_BORE_DIAMETER)
groove2_height = GROOVE2_DEPTH + WALL_THICKNESS
s3d.cut(lower_body, s3d.at(s3d.cylinder("outer_recess", GROOVE2_DIAMETER, groove2_height), z=PULLEY_WIDTH - GROOVE2_DEPTH - groove2_height / 2))
s3d.hole(lower_body, MOUNTING_HOLE_DIAMETER, on=[(-MOUNTING_HOLE_RADIUS, 0), (MOUNTING_HOLE_RADIUS, 0)])