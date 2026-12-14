import sand3d as s3d

INNER_RADIUS = 8.5
OUTER_RADIUS = 26.0
THICKNESS = 1.6
GROOVE_COUNT = 18
GROOVE_WIDTH = 0.65
GROOVE_DEPTH = 0.45

washer = s3d.tube("Patterned washer", OUTER_RADIUS * 2, INNER_RADIUS * 2, THICKNESS)
cutter_height = GROOVE_DEPTH + 0.2
groove_length = OUTER_RADIUS - INNER_RADIUS
groove_center_radius = (OUTER_RADIUS + INNER_RADIUS) / 2
cutter = s3d.box("groove cutter", groove_length, GROOVE_WIDTH, cutter_height)
cutter = s3d.at(cutter, x=groove_center_radius, z=THICKNESS / 2 - GROOVE_DEPTH + cutter_height / 2)
s3d.cut(washer, s3d.at(cutter, on=s3d.ring(GROOVE_COUNT, groove_center_radius)))