import sand3d as s3d

PROFILE_TOP = 40.0
PROFILE_STEP_X = 10.11
PROFILE_SLOPE_END_X = 20.0
PROFILE_RIGHT = 30.0
PROFILE_LOWER_Z = 10.0
BODY_DEPTH = 30.0
CUT_START_ALONG_DEPTH = PROFILE_STEP_X
CUT_END_ALONG_DEPTH = 54.53
CUT_TOP_OFFSET = 10.0
CUT_BOTTOM_OFFSET = 20.0
CUT_DEPTH = 35.0

body = s3d.extrude("ParametricBody", s3d.poly([(0, 0), (PROFILE_RIGHT, 0), (PROFILE_RIGHT, PROFILE_LOWER_Z), (PROFILE_SLOPE_END_X, PROFILE_LOWER_Z), (PROFILE_STEP_X, PROFILE_TOP), (0, PROFILE_TOP)]), BODY_DEPTH)
body = s3d.at(body, rx=90, x=-PROFILE_RIGHT / 2, y=BODY_DEPTH / 2)
cut_width = PROFILE_STEP_X
cut_length = CUT_END_ALONG_DEPTH - CUT_START_ALONG_DEPTH
cut_bottom_z = PROFILE_TOP - CUT_BOTTOM_OFFSET
cutter_bottom_z = PROFILE_TOP - CUT_TOP_OFFSET - CUT_DEPTH
cutter = s3d.box("SketchCutTool", cut_width, cut_length, cut_bottom_z - cutter_bottom_z)
cutter = s3d.at(cutter, x=cut_width / 2 - PROFILE_RIGHT / 2, y=(CUT_START_ALONG_DEPTH + CUT_END_ALONG_DEPTH) / 2 - BODY_DEPTH / 2, z=cutter_bottom_z)
s3d.cut(body, cutter)