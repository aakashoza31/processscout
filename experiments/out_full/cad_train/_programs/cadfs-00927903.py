import sand3d as s3d

WIDTH = 580
LOWER_WIDTH = 505
HEIGHT = 860
STEP_HEIGHT = 90
PLATE_OFFSET = 25
PLATE_DEPTH = 19
CUT_OFFSET = 19
CUT_WIDTH = 9.5
CUT_BOTTOM = 102
CUT_HEIGHT = 19

plate = s3d.extrude("Plate", s3d.poly([(0, 0), (LOWER_WIDTH, 0), (LOWER_WIDTH, STEP_HEIGHT), (WIDTH, STEP_HEIGHT), (WIDTH, HEIGHT), (0, HEIGHT)]), PLATE_DEPTH, on=s3d.Frame((-PLATE_OFFSET, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
tool = s3d.at(s3d.box("ThroughCut", CUT_WIDTH, 2 * (WIDTH + LOWER_WIDTH), CUT_HEIGHT), x=-CUT_OFFSET + CUT_WIDTH / 2, y=-WIDTH / 2, z=CUT_BOTTOM)
s3d.cut(plate, tool)