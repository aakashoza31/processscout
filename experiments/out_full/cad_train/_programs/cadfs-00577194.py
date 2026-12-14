import sand3d as s3d
OVERALL_WIDTH = 86.63
OVERALL_HEIGHT = 54.68
EXTRUSION_DEPTH = 50.8
INNER_RIGHT = 71.95
CUT_DEPTH = 25.4
CUT_Z_BOTTOM = -38.85
CUT_Z_TOP = -13.88
body = s3d.box("FeatureBody", OVERALL_WIDTH, OVERALL_HEIGHT, EXTRUSION_DEPTH)
cut_width = OVERALL_WIDTH - INNER_RIGHT
cut_height = CUT_Z_TOP - CUT_Z_BOTTOM
cutter = s3d.box("CutTool", cut_width, CUT_DEPTH, cut_height)
cutter = s3d.at(cutter, x=INNER_RIGHT + cut_width / 2 - OVERALL_WIDTH / 2, y=OVERALL_HEIGHT / 2 - CUT_DEPTH / 2, z=(CUT_Z_BOTTOM + CUT_Z_TOP) / 2 + EXTRUSION_DEPTH / 2)
s3d.cut(body, cutter)