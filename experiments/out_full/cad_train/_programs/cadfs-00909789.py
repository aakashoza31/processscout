import sand3d as s3d

X_LEFT = -46.53
X_INNER = 0.0
X_UPPER_LEFT = -10.96
X_RIGHT_LOWER = 17.92
X_RIGHT_TOP = 35.36
Y_TOP = 55.7
Y_BOTTOM_MAIN = -40.14
Y_BOTTOM_LOWER = -40.42
Y_LOWER_TOP = -26.81
FIRST_OFFSET = 25.4
FIRST_DEPTH = 10.922
SECOND_DEPTH = 13.462
THIRD_DEPTH = 9.906

x_shift = -(X_LEFT + X_RIGHT_TOP) / 2
y_shift = -(Y_BOTTOM_LOWER + Y_TOP) / 2
z_first = FIRST_OFFSET
z_second = z_first + FIRST_DEPTH
z_third = z_second + SECOND_DEPTH

lower_left = s3d.at(s3d.box("lower left", X_INNER - X_LEFT, Y_TOP - Y_BOTTOM_MAIN, FIRST_DEPTH), x=(X_LEFT + X_INNER) / 2 + x_shift, y=(Y_BOTTOM_MAIN + Y_TOP) / 2 + y_shift, z=0)
lower_right = s3d.at(s3d.box("lower right", X_RIGHT_LOWER - X_INNER, Y_LOWER_TOP - Y_BOTTOM_LOWER, FIRST_DEPTH), x=(X_INNER + X_RIGHT_LOWER) / 2 + x_shift, y=(Y_BOTTOM_LOWER + Y_LOWER_TOP) / 2 + y_shift, z=0)
mid_left = s3d.at(s3d.box("middle left", X_INNER - X_UPPER_LEFT, Y_TOP - Y_BOTTOM_MAIN, SECOND_DEPTH), x=(X_UPPER_LEFT + X_INNER) / 2 + x_shift, y=(Y_BOTTOM_MAIN + Y_TOP) / 2 + y_shift, z=FIRST_DEPTH)
mid_right = s3d.at(s3d.box("middle right", X_RIGHT_LOWER - X_INNER, Y_LOWER_TOP - Y_BOTTOM_LOWER, SECOND_DEPTH), x=(X_INNER + X_RIGHT_LOWER) / 2 + x_shift, y=(Y_BOTTOM_LOWER + Y_LOWER_TOP) / 2 + y_shift, z=FIRST_DEPTH)
top = s3d.at(s3d.box("top", X_RIGHT_TOP - X_UPPER_LEFT, Y_TOP - Y_BOTTOM_LOWER, THIRD_DEPTH), x=(X_UPPER_LEFT + X_RIGHT_TOP) / 2 + x_shift, y=(Y_BOTTOM_LOWER + Y_TOP) / 2 + y_shift, z=FIRST_DEPTH + SECOND_DEPTH)
solid = s3d.join(lower_left, lower_right, mid_left, mid_right, top)
