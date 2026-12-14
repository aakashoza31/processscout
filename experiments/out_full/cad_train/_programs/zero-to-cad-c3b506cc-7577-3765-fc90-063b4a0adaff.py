import sand3d as s3d

MAIN_DIAMETER = 30
BRANCH_DIAMETER = 20
MAIN_LENGTH = 80
BRANCH_LENGTH = 50
FILLET_RADIUS = 2
CHAMFER_DEPTH = 2
FLANGE_THICKNESS = 5
FLANGE_OUTER_RADIUS = 25
BOLT_HOLE_DIA = 5
BOLT_PATTERN_RADIUS = 18
BOLT_COUNT = 4

main = s3d.at(s3d.cylinder("tee_flange", MAIN_DIAMETER, MAIN_LENGTH), x=-45, y=0, z=25, ry=90)
branch_straight = s3d.at(s3d.cylinder("branch", BRANCH_DIAMETER, BRANCH_LENGTH - CHAMFER_DEPTH), x=-45, y=0, z=25)
branch_end = s3d.at(s3d.cone("branch_chamfer", BRANCH_DIAMETER, CHAMFER_DEPTH, d2=BRANCH_DIAMETER - 2 * CHAMFER_DEPTH), x=-45, y=0, z=25 + BRANCH_LENGTH - CHAMFER_DEPTH)
s3d.join(branch_straight, branch_end)
s3d.join(main, branch_straight)
s3d.fillet(main, FILLET_RADIUS)
flange = s3d.at(s3d.tube("flange", 2 * FLANGE_OUTER_RADIUS, MAIN_DIAMETER, 2 * FLANGE_THICKNESS), x=30, y=0, z=25, ry=90)
s3d.join(main, flange)
flange_face = s3d.Frame((30, 0, 25), normal=(1, 0, 0))
s3d.hole(main, BOLT_HOLE_DIA, depth=2 * FLANGE_THICKNESS, on=s3d.ring(BOLT_COUNT, BOLT_PATTERN_RADIUS, on=flange_face))