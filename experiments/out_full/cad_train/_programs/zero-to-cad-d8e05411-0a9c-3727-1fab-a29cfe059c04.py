import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_HEIGHT = 20.0
STEP_WIDTH = 60.0
STEP_DEPTH = 40.0
STEP_HEIGHT = 15.0
GROOVE_WIDTH = 20.0
GROOVE_DEPTH = 5.0
GROOVE_LENGTH = 60.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
CHAMFER_SIZE = 2.0

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
step = s3d.at(s3d.box("step", STEP_WIDTH, STEP_DEPTH, STEP_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, step)
groove_profile = s3d.poly([(-GROOVE_WIDTH / 2, BASE_HEIGHT + STEP_HEIGHT), (0, BASE_HEIGHT + STEP_HEIGHT - GROOVE_DEPTH), (GROOVE_WIDTH / 2, BASE_HEIGHT + STEP_HEIGHT)])
groove_frame = s3d.Frame((0, -GROOVE_LENGTH, 0), normal=(0, 1, 0), up=(0, 0, 1))
groove_tool = s3d.extrude("groove_tool", groove_profile, GROOVE_LENGTH * 2, on=groove_frame)
s3d.cut(base, groove_tool)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))