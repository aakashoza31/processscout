import sand3d as s3d

OUTER_RADIUS = 3.1
INNER_RADIUS = 1.1
TOTAL_HEIGHT = 10.0
LOWER_FULL_HEIGHT = 4.7
CHORD_Y = 1.9
SEGMENT_COUNT = 128

body = s3d.cylinder("body", 2 * OUTER_RADIUS, TOTAL_HEIGHT)
s3d.hole(body, 2 * INNER_RADIUS)
cut_depth = OUTER_RADIUS - CHORD_Y + 1.0
cut_center_y = CHORD_Y + cut_depth / 2.0
upper_cut = s3d.box("upper cut", 2 * OUTER_RADIUS + 2.0, cut_depth, TOTAL_HEIGHT - LOWER_FULL_HEIGHT + 2.0)
upper_cut = s3d.at(upper_cut, y=cut_center_y, z=LOWER_FULL_HEIGHT)
s3d.cut(body, upper_cut)
