import sand3d as s3d

LENGTH = 215.0
WIDTH = 115.0
BASE_DEPTH = 22.0
RAISED_DEPTH = 30.0
STEP_X = 200.0
STEP_Y = 2.0
STEP_TOP_Y = WIDTH - STEP_Y

base = s3d.box("Base", LENGTH, WIDTH, BASE_DEPTH)
raised = s3d.extrude("RaisedRegion", s3d.poly([(-LENGTH / 2, -WIDTH / 2), (LENGTH / 2, -WIDTH / 2), (LENGTH / 2, -WIDTH / 2 + STEP_Y), (STEP_X - LENGTH / 2, -WIDTH / 2 + STEP_Y), (STEP_X - LENGTH / 2, -WIDTH / 2 + STEP_TOP_Y), (LENGTH / 2, -WIDTH / 2 + STEP_TOP_Y), (LENGTH / 2, WIDTH / 2), (-LENGTH / 2, WIDTH / 2)]), RAISED_DEPTH - BASE_DEPTH, on=s3d.Frame((0, 0, BASE_DEPTH)))
s3d.join(base, raised)