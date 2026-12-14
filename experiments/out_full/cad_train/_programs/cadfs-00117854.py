import sand3d as s3d

WALL_THICKNESS = 2.0
DIAGONAL_OFFSET = 34.64
LOWER_VERTICAL = 20.0
DIAGONAL_HEIGHT = 60.0
UPPER_VERTICAL = 20.0
LONG_HEIGHT = 280.0
EXTRUSION_DEPTH = 280.0

x_outer = DIAGONAL_OFFSET / 2
y_lower_corner = LOWER_VERTICAL
y_diagonal_end = y_lower_corner + DIAGONAL_HEIGHT
y_upper_corner = y_diagonal_end + UPPER_VERTICAL
y_end = y_upper_corner + LONG_HEIGHT
x_diagonal_outer = -DIAGONAL_OFFSET / 2
x_inner = x_outer + WALL_THICKNESS
x_diagonal_inner = x_diagonal_outer + WALL_THICKNESS

profile = [
    (x_outer, 0),
    (x_outer, y_lower_corner),
    (x_diagonal_outer, y_diagonal_end),
    (x_outer, y_upper_corner),
    (x_outer, y_end),
    (x_inner, y_end),
    (x_inner, y_upper_corner),
    (x_diagonal_inner, y_diagonal_end),
    (x_inner, y_lower_corner),
    (x_inner, 0),
]
part = s3d.extrude("ParametricExtrusion", s3d.poly(profile), EXTRUSION_DEPTH)