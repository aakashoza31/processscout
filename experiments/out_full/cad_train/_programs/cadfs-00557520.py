import sand3d as s3d

OUTER_RADIUS = 44.45
BASE_INNER_RADIUS = 36.51
RIGHT_INNER_RADIUS = 41.2
LEFT_INNER_RADIUS = 41.45
INTERMEDIATE_INNER_RADIUS = 37.5
BODY_DEPTH = 55
OFFSET_DISTANCE = 25
RIGHT_CUT_DEPTH = 10
LEFT_CUT_DEPTH = 5
INTERMEDIATE_CUT_DEPTH = 37

x_start = -OFFSET_DISTANCE
x_end = x_start + BODY_DEPTH
x_left_cut_end = x_start + LEFT_CUT_DEPTH
x_intermediate_cut_end = x_start + INTERMEDIATE_CUT_DEPTH
x_right_cut_start = x_end - RIGHT_CUT_DEPTH
x_mid = (x_start + x_end) / 2

profile = [
    (OUTER_RADIUS, x_start - x_mid),
    (OUTER_RADIUS, x_end - x_mid),
    (RIGHT_INNER_RADIUS, x_end - x_mid),
    (RIGHT_INNER_RADIUS, x_right_cut_start - x_mid),
    (BASE_INNER_RADIUS, x_right_cut_start - x_mid),
    (BASE_INNER_RADIUS, x_intermediate_cut_end - x_mid),
    (INTERMEDIATE_INNER_RADIUS, x_intermediate_cut_end - x_mid),
    (INTERMEDIATE_INNER_RADIUS, x_left_cut_end - x_mid),
    (LEFT_INNER_RADIUS, x_left_cut_end - x_mid),
    (LEFT_INNER_RADIUS, x_start - x_mid),
]

body = s3d.revolve("Mesh", profile)
body = s3d.transform(body, ry=90, z=OUTER_RADIUS)