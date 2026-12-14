import sand3d as s3d

BASE_DIAMETER = 60
BASE_THICKNESS = 10
FLANGE_OUTER_DIAMETER = 80
FLANGE_THICKNESS = 8
NOZZLE_RADIUS = 12
NOZZLE_LENGTH = 30
BRANCH_RADIUS = NOZZLE_RADIUS
BRANCH_LENGTH = 50

base_plate = s3d.cylinder("base_plate", BASE_DIAMETER, BASE_THICKNESS)
flange_outer = s3d.at(s3d.cylinder("flange_outer", FLANGE_OUTER_DIAMETER, FLANGE_THICKNESS), z=BASE_THICKNESS)
nozzle_outer = s3d.at(s3d.cylinder("nozzle_outer", NOZZLE_RADIUS * 2, NOZZLE_LENGTH), z=BASE_THICKNESS + FLANGE_THICKNESS)
branch_outer = s3d.at(s3d.cylinder("branch_outer", BRANCH_RADIUS * 2, BRANCH_LENGTH), x=-BRANCH_LENGTH / 2, z=BASE_THICKNESS + FLANGE_THICKNESS + NOZZLE_LENGTH / 2, ry=90)
result = s3d.join(base_plate, flange_outer, nozzle_outer, branch_outer)