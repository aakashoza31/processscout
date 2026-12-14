import sand3d as s3d

LEG_LENGTH = 30.0
LEG_THICKNESS = 3.0
HEIGHT = 160.0
INSIDE_FILLET_RADIUS = 3.0
CUT_START_X = -10.0
CUT_END_X = 40.0
CUT_TOP_Z = 170.0
CUT_END_Z = 120.0
CUT_DEPTH = 25.0
HOLE_DIAMETER = 6.8
HOLE_X = 12.5

profile = s3d.poly([(0, 0), (LEG_LENGTH, 0), (LEG_LENGTH, LEG_THICKNESS), (LEG_THICKNESS + INSIDE_FILLET_RADIUS, LEG_THICKNESS), s3d.arc(center=(LEG_THICKNESS + INSIDE_FILLET_RADIUS, LEG_THICKNESS + INSIDE_FILLET_RADIUS), r=INSIDE_FILLET_RADIUS, start=-90, end=-180), (0, LEG_LENGTH)])
bracket = s3d.extrude("L_bracket", profile, HEIGHT)
cut_profile = s3d.poly([(CUT_START_X, CUT_TOP_Z), (CUT_END_X, CUT_TOP_Z), (CUT_END_X, CUT_END_Z)])
cut_tool = s3d.at(s3d.extrude("diagonal_cut", cut_profile, CUT_DEPTH + 0.02), y=CUT_DEPTH + 0.01, rx=90)
bracket = s3d.cut(bracket, cut_tool)
s3d.hole(bracket, HOLE_DIAMETER, depth=LEG_THICKNESS + 0.02, on=[s3d.Frame((HOLE_X, LEG_THICKNESS / 2, 140), normal=(0, 1, 0)), s3d.Frame((HOLE_X, LEG_THICKNESS / 2, 90), normal=(0, 1, 0))])