import sand3d as s3d

SHAFT_RADIUS = 1.5
SHAFT_LENGTH = 101.6
FLANGE_RADIUS = 10.49
FLANGE_THICKNESS = 3.175
CUT_WIDTH = 10.08
CUT_START = 44.26
CUT_END = 57.14
CUT_DEPTH = 1.5
DETAIL_WIDTH = 3.0
DETAIL_LENGTH = 53.95 - 50.7
DETAIL_HEIGHT = 0.772
DETAIL_CENTER = (50.7 + 53.95) / 2

shaft = s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH)
flange = s3d.at(s3d.cylinder("flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS), z=SHAFT_LENGTH)
shaft = s3d.join(shaft, flange)
cut_length = CUT_END - CUT_START
cutter = s3d.at(s3d.box("shaft notch", CUT_WIDTH, CUT_DEPTH, cut_length), y=SHAFT_RADIUS - CUT_DEPTH, z=CUT_START)
shaft = s3d.cut(shaft, cutter)
detail = s3d.at(s3d.box("raised detail", DETAIL_WIDTH, DETAIL_HEIGHT, DETAIL_LENGTH), y=SHAFT_RADIUS - CUT_DEPTH, z=DETAIL_CENTER - DETAIL_LENGTH / 2)
shaft = s3d.join(shaft, detail)