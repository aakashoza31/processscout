import sand3d as s3d

WIDTH = 76.2
HEIGHT = 50.8
DEPTH = 63.5
CUT_DEPTH = 25.4
STEP_X = 25.4
STEP_Y = 12.7
STEP_Z = 12.7
SLOPE_TOP = DEPTH / 2

solid = s3d.box("ParametricSolid", WIDTH, HEIGHT, DEPTH)
slope_tool = s3d.extrude("SlopedCut", s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), (WIDTH / 2, SLOPE_TOP)]), CUT_DEPTH)
slope_tool = s3d.at(slope_tool, x=0, y=HEIGHT / 2, rx=90)
s3d.cut(solid, slope_tool)
step_tool = s3d.box("StepCut", WIDTH - STEP_X, HEIGHT - STEP_Y, DEPTH - STEP_Z)
step_tool = s3d.at(step_tool, x=STEP_X / 2, y=STEP_Y / 2, z=STEP_Z)
s3d.cut(solid, step_tool)