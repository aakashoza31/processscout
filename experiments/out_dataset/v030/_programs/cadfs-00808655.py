import sand3d as s3d

OUTER_DIAMETER = 25.4
LENGTH = 50.8
BORE_DIAMETER = 20.6375
END_CHAMFER = 1.5875
GROOVE_DEPTH = 0.762
GROOVE_WIDTH = 0.762
GROOVE_INNER_OFFSET = 19.7612

outer_radius = OUTER_DIAMETER / 2
half_length = LENGTH / 2
bore_radius = BORE_DIAMETER / 2
groove_radius = outer_radius - GROOVE_DEPTH
groove_outer_offset = GROOVE_INNER_OFFSET + GROOVE_WIDTH
outer_end_radius = outer_radius - END_CHAMFER

s3d.revolve("ParametricSleevedBody", [
    (outer_end_radius, -half_length),
    (outer_radius, -half_length + END_CHAMFER),
    (outer_radius, -groove_outer_offset),
    (groove_radius, -groove_outer_offset),
    (groove_radius, -GROOVE_INNER_OFFSET),
    (outer_radius, -GROOVE_INNER_OFFSET),
    (outer_radius, GROOVE_INNER_OFFSET),
    (groove_radius, GROOVE_INNER_OFFSET),
    (groove_radius, groove_outer_offset),
    (outer_radius, groove_outer_offset),
    (outer_radius, half_length - END_CHAMFER),
    (outer_end_radius, half_length),
    (bore_radius, half_length),
    (bore_radius, -half_length),
])