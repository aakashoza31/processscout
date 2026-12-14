import sand3d as s3d

MAIN_PIPE_OUTER_DIA = 30.0
MAIN_PIPE_WALL_THK = 2.0
MAIN_PIPE_LENGTH = 80.0
BRANCH_OUTER_DIA = 30.0
BRANCH_WALL_THK = 2.0
BRANCH_LENGTH = 50.0
FLANGE_RADIUS = 40.0
FLANGE_THICKNESS = 8.0
HOLE_DIA = 6.0
HOLE_ROWS = 3
HOLE_COLS = 4
HOLE_PITCH_X = 15.0
HOLE_PITCH_Y = 15.0
CHAMFER_SIZE = 1.0

BOOLEAN_MARGIN = CHAMFER_SIZE + MAIN_PIPE_WALL_THK
MAIN_PIPE_INNER_DIA = MAIN_PIPE_OUTER_DIA - 2 * MAIN_PIPE_WALL_THK
BRANCH_INNER_DIA = BRANCH_OUTER_DIA - 2 * BRANCH_WALL_THK

main = s3d.extrude("main pipe", s3d.circle(MAIN_PIPE_OUTER_DIA), MAIN_PIPE_LENGTH, both=True)
main = s3d.at(main, x=-FLANGE_THICKNESS / 2, z=MAIN_PIPE_LENGTH / 2)
branch = s3d.extrude("branch", s3d.circle(BRANCH_OUTER_DIA), BRANCH_LENGTH, both=True)
branch = s3d.at(branch, ry=90, x=-FLANGE_THICKNESS / 2, z=MAIN_PIPE_LENGTH / 2)
s3d.join(main, branch)

flange = s3d.extrude("flange", s3d.circle(2 * FLANGE_RADIUS), FLANGE_THICKNESS, both=True)
flange = s3d.at(flange, ry=90, x=BRANCH_LENGTH / 2, z=MAIN_PIPE_LENGTH / 2)
s3d.chamfer(flange, CHAMFER_SIZE, angle=45)
s3d.join(main, flange)

main_bore = s3d.extrude("main bore", s3d.circle(MAIN_PIPE_INNER_DIA), MAIN_PIPE_LENGTH + 2 * BOOLEAN_MARGIN, both=True)
main_bore = s3d.at(main_bore, x=-FLANGE_THICKNESS / 2, z=MAIN_PIPE_LENGTH / 2)
s3d.cut(main, main_bore)
branch_bore = s3d.extrude("branch bore", s3d.circle(BRANCH_INNER_DIA), BRANCH_LENGTH + 2 * BOOLEAN_MARGIN, both=True)
branch_bore = s3d.at(branch_bore, ry=90, x=-FLANGE_THICKNESS / 2, z=MAIN_PIPE_LENGTH / 2)
s3d.cut(main, branch_bore)

hole_frame = s3d.Frame((BRANCH_LENGTH / 2, 0, MAIN_PIPE_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(main, HOLE_DIA, depth=FLANGE_THICKNESS + 2 * BOOLEAN_MARGIN, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y, on=hole_frame))