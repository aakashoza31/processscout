import sand3d as s3d

INNER_RADIUS = 8
BOTTOM_OUTER_RADIUS = 8.5
UPPER_INNER_RADIUS = 10
UPPER_OUTER_RADIUS = 10.5
TOP_Z = 20
LOWER_TANGENT_Z = 7.76

# Rounded sketch coordinates (radius, height) sample the four curved transitions.
profile_points = [
    (INNER_RADIUS, 0),
    (INNER_RADIUS, LOWER_TANGENT_Z),
    (8.03, 7.99),
    (8.11, 8.21),
    (9.89, 11.79),
    (9.97, 12.01),
    (UPPER_INNER_RADIUS, 12.24),
    (UPPER_INNER_RADIUS, TOP_Z),
    (UPPER_OUTER_RADIUS, TOP_Z),
    (UPPER_OUTER_RADIUS, 12.24),
    (10.47, 12.01),
    (10.39, 11.79),
    (8.61, 8.21),
    (8.53, 7.99),
    (BOTTOM_OUTER_RADIUS, LOWER_TANGENT_Z),
    (BOTTOM_OUTER_RADIUS, 0),
]
shell = s3d.revolve("RevolvedShell", s3d.poly(profile_points))
s3d.at(shell, x=-0.0238)