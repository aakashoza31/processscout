import sand3d as s3d
LENGTH = 1100.0
OUTER_RADIUS = 55.8
INNER_RADIUS = 50.8
END_CAP_DEPTH = 25.0
RIGHT_END_CAP_RADIUS = 54.33
LEFT_END_CAP_RADIUS = 53.79
HOLE_RADIUS = 44.45
HOLE_COUNT = 9
HOLE_SPACING = 110.0
FIRST_HOLE_X = 100.0
HOLE_DEPTH = 25.0
body = s3d.at(s3d.cylinder("body", 2 * OUTER_RADIUS, LENGTH), ry=90, x=-LENGTH / 2, z=OUTER_RADIUS)
inside = s3d.at(s3d.cylinder("cavity", 2 * INNER_RADIUS, LENGTH - 2 * END_CAP_DEPTH), ry=90, x=-LENGTH / 2 + END_CAP_DEPTH, z=OUTER_RADIUS)
s3d.cut(body, inside)
right = s3d.at(s3d.cylinder("right_cap", 2 * RIGHT_END_CAP_RADIUS, END_CAP_DEPTH), ry=90, x=LENGTH / 2 - END_CAP_DEPTH, z=OUTER_RADIUS)
left = s3d.at(s3d.cylinder("left_cap", 2 * LEFT_END_CAP_RADIUS, END_CAP_DEPTH), ry=90, x=-LENGTH / 2, z=OUTER_RADIUS)
s3d.join(body, right, left)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=FIRST_HOLE_X + (HOLE_COUNT - 1) * HOLE_SPACING / 2 - LENGTH / 2, z=2 * OUTER_RADIUS))