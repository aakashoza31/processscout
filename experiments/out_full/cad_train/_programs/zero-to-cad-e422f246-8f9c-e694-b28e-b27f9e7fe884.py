import sand3d as s3d

OUTER_DIA = 80.0
INNER_DIA = 40.0
HOUSING_LENGTH = 60.0
FLANGE_THICKNESS = 10.0
FLANGE_DIA = 100.0
OIL_GROOVE_WIDTH = 8.0
OIL_GROOVE_DEPTH = 5.0
SPLIT_GAP = 1.5
HOLE_DIA = 5.0
HOLE_PITCH_RADIUS = FLANGE_DIA / 2 - 15.0
HOLE_COUNT = 4
CHAMFER_SIZE = 1.0
WALL_THICKNESS = (OUTER_DIA - INNER_DIA) / 2
SPLIT_LENGTH = 30.0

shell = s3d.at(s3d.cylinder("housing", OUTER_DIA, HOUSING_LENGTH), z=FLANGE_THICKNESS)
s3d.hole(shell, INNER_DIA)
lower_flange = s3d.cylinder("lower flange", FLANGE_DIA, FLANGE_THICKNESS)
upper_flange = s3d.at(s3d.cylinder("upper flange", FLANGE_DIA, FLANGE_THICKNESS), z=HOUSING_LENGTH + FLANGE_THICKNESS)
s3d.join(shell, lower_flange, upper_flange)
groove = s3d.at(s3d.cylinder("oil groove cutter", OUTER_DIA - 2 * OIL_GROOVE_DEPTH, OIL_GROOVE_WIDTH), z=FLANGE_THICKNESS + HOUSING_LENGTH / 2 - OIL_GROOVE_WIDTH / 2)
s3d.cut(shell, groove)
s3d.hole(shell, HOLE_DIA, on=s3d.ring(HOLE_COUNT, HOLE_PITCH_RADIUS))
s3d.chamfer(shell, CHAMFER_SIZE, edges="top")