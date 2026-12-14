import sand3d as s3d

JAW_LENGTH = 70.0
JAW_THICKNESS = 10.0
BASE_HEIGHT = 12.0
CUT_NOTCH_WIDTH = 15.0
CUT_NOTCH_DEPTH = 6.0
CUT_NOTCH_OFFSET = 5.0
PILOT_HOLE_DIAMETER = 4.0
PILOT_HOLE_OFFSET = 20.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 4.0
RIB_THICKNESS = 3.0
CHAMFER_DIST = 0.5

overall_half_width = JAW_THICKNESS / 2 + RIB_THICKNESS
jaw = s3d.extrude("jaw", s3d.poly([(-JAW_LENGTH / 2 + CHAMFER_DIST, -overall_half_width), (JAW_LENGTH / 2 - CHAMFER_DIST, -overall_half_width), (JAW_LENGTH / 2, -overall_half_width + CHAMFER_DIST), (JAW_LENGTH / 2, overall_half_width - CHAMFER_DIST), (JAW_LENGTH / 2 - CHAMFER_DIST, overall_half_width), (-JAW_LENGTH / 2 + CHAMFER_DIST, overall_half_width), (-JAW_LENGTH / 2, overall_half_width - CHAMFER_DIST), (-JAW_LENGTH / 2, -overall_half_width + CHAMFER_DIST)]), BASE_HEIGHT)
s3d.hole(jaw, PILOT_HOLE_DIAMETER, on=(PILOT_HOLE_OFFSET, 0), depth=BASE_HEIGHT)
notch = s3d.box("notch", CUT_NOTCH_WIDTH, CUT_NOTCH_DEPTH + RIB_THICKNESS, CUT_NOTCH_DEPTH)
notch_x = JAW_LENGTH / 2 - CUT_NOTCH_OFFSET - CUT_NOTCH_WIDTH / 2
notch = s3d.at(notch, x=notch_x, y=JAW_THICKNESS / 2 - (CUT_NOTCH_DEPTH + RIB_THICKNESS) / 2, z=(BASE_HEIGHT - CUT_NOTCH_DEPTH) / 2)
s3d.cut(jaw, notch)
groove = s3d.box("groove", JAW_LENGTH - 10, GROOVE_WIDTH, GROOVE_DEPTH)
groove = s3d.at(groove, z=BASE_HEIGHT - GROOVE_DEPTH)
s3d.cut(jaw, groove)