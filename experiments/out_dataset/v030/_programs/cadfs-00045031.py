import sand3d as s3d

A_X = -75.29
A_Y = -75.5
B_X = 76.11
B_Y = -75.5
C_X = 76.11
C_Y = 34.8
D_X = 151.2
D_Y = 114.77
E_X = 55.35
E_Y = 105.0
EXTRUSION_DEPTH = 5.08

profile = s3d.poly([
    (A_X, A_Y),
    (B_X, B_Y),
    s3d.spline([
        (B_X, B_Y),
        (C_X, C_Y),
        (D_X, D_Y),
        (E_X, E_Y),
        (A_X, A_Y),
    ], tangents=((-145.04, 493.93), (-315.04, -684.4)))
])
shape = s3d.extrude("extruded_fit_spline", profile, EXTRUSION_DEPTH)
s3d.at(shape, x=-37.95, y=-19.64)