import sand3d as s3d

OVERALL_WIDTH = 2.0 * 28.75
OVERALL_DEPTH = 2.0 * 16.11
OVERALL_HEIGHT = 25.4
NOTCH_RADIUS = 13.46
NOTCH_EDGE_Y = OVERALL_DEPTH / 2.0

body = s3d.box("Notched_Block", OVERALL_WIDTH, OVERALL_DEPTH, OVERALL_HEIGHT)
cutter = s3d.at(s3d.cylinder("Semicircular_Notch_Cutter", 2 * NOTCH_RADIUS, OVERALL_HEIGHT + 2.0), y=NOTCH_EDGE_Y, z=-1.0)
s3d.cut(body, cutter)