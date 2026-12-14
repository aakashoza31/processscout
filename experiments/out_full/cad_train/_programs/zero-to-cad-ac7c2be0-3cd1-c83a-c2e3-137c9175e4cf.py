import sand3d as s3d
MAIN_RADIUS = 12
MAIN_LENGTH = 80
BRANCH_RADIUS = 10
BRANCH_LENGTH = 60
CHAMFER_DIST = 2
CLEARANCE_DIAMETER = 11
MOUNTING_HOLE_DIA = 5
MOUNTING_HOLE_SPACING = 40
FLANGE_WIDTH = 30
FLANGE_HEIGHT = 40
FLANGE_THICKNESS = 5
POCKET_WIDTH = 20
POCKET_HEIGHT = 10
POCKET_RADIUS = 3
POCKET_DEPTH = 8
POCKET_CENTER_Z = MAIN_LENGTH / 2
EDGE_CHAMFER = 0.5
CUTTER_EXTRA = 2
BRANCH_CUTTER_LENGTH = 2 * BRANCH_LENGTH + CUTTER_EXTRA
HOLE_CUTTER_LENGTH = 2 * BRANCH_LENGTH + 2 * FLANGE_THICKNESS + CUTTER_EXTRA
POCKET_CUTTER_DEPTH = POCKET_DEPTH + CUTTER_EXTRA
Y_SHIFT = FLANGE_WIDTH / 4
PIPE_Y = -Y_SHIFT
FLANGE_Y = PIPE_Y + MAIN_RADIUS
main = s3d.at(s3d.cylinder("upright", 2 * MAIN_RADIUS, MAIN_LENGTH), y=PIPE_Y)
branch = s3d.extrude("branch", s3d.circle(2 * BRANCH_RADIUS), 2 * BRANCH_LENGTH, both=True)
branch = s3d.at(branch, y=PIPE_Y, z=MAIN_LENGTH / 2, ry=90)
s3d.chamfer(branch, CHAMFER_DIST, edges="top bottom", angle=30)
tee = s3d.join(main, branch)
clearance = s3d.extrude("branch clearance", s3d.circle(CLEARANCE_DIAMETER), BRANCH_CUTTER_LENGTH, both=True)
clearance = s3d.at(clearance, y=PIPE_Y, z=MAIN_LENGTH / 2, ry=90)
s3d.cut(tee, clearance)
flange = s3d.box("flange", FLANGE_THICKNESS, FLANGE_WIDTH, FLANGE_HEIGHT)
flange = s3d.at(flange, x=FLANGE_THICKNESS / 2, y=FLANGE_Y, z=(MAIN_LENGTH - FLANGE_HEIGHT) / 2)
s3d.join(tee, flange)
hole_frames = s3d.grid(2, 2, FLANGE_WIDTH / 2, FLANGE_HEIGHT / 2).move(y=PIPE_Y, z=MAIN_LENGTH / 2).turn(ry=90)
s3d.hole(tee, MOUNTING_HOLE_DIA, depth=HOLE_CUTTER_LENGTH, on=hole_frames)
pocket_outer = s3d.box("pocket outer", POCKET_CUTTER_DEPTH, POCKET_WIDTH, POCKET_HEIGHT)
pocket_outer = s3d.at(pocket_outer, x=POCKET_CUTTER_DEPTH / 2, y=PIPE_Y, z=POCKET_CENTER_Z)
pocket_core = s3d.extrude("pocket island", s3d.circle(2 * POCKET_RADIUS), POCKET_CUTTER_DEPTH, both=True)
pocket_core = s3d.at(pocket_core, x=POCKET_CUTTER_DEPTH / 2, y=PIPE_Y, z=POCKET_CENTER_Z, ry=90)
s3d.cut(pocket_outer, pocket_core)
s3d.cut(tee, pocket_outer)
s3d.chamfer(tee, EDGE_CHAMFER, angle=45)