import sand3d as s3d
OUTER_RADIUS_A = 490
OUTER_RADIUS_B = 502
OUTER_CENTER_X = 0
OUTER_CENTER_Y = 0
OUTER_OFFSET_X = 0
OUTER_OFFSET_Y = -20
SOLID_DEPTH = 200
SKETCH_OFFSET = 25.4
CUT_RADIUS = 125
CUT_RECT_HALF_WIDTH = 40
CUT_RECT_TOP_Y = 0
CUT_RECT_BOTTOM_Y = -158
CUT_RECT_WIDTH = 2 * CUT_RECT_HALF_WIDTH
CUT_RECT_DEPTH = CUT_RECT_TOP_Y - CUT_RECT_BOTTOM_Y
CUT_DEPTH = 469.9
SEGMENT_COUNT = 128

base = s3d.extrude("outer A", s3d.circle(2 * OUTER_RADIUS_A), SOLID_DEPTH)
base = s3d.at(base, x=OUTER_CENTER_X, y=OUTER_CENTER_Y + 10)
outer_b = s3d.extrude("outer B", s3d.circle(2 * OUTER_RADIUS_B), SOLID_DEPTH)
outer_b = s3d.at(outer_b, x=OUTER_OFFSET_X, y=OUTER_OFFSET_Y + 10)
s3d.join(base, outer_b)
s3d.hole(base, 2 * CUT_RADIUS, on=(0, 10))
cut_extension = s3d.extrude("cut rectangle", s3d.rect(CUT_RECT_WIDTH, CUT_RECT_DEPTH), SOLID_DEPTH)
cut_extension = s3d.at(cut_extension, y=(CUT_RECT_TOP_Y + CUT_RECT_BOTTOM_Y) / 2 + 10)
s3d.cut(base, cut_extension)