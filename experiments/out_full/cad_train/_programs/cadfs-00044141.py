import sand3d as s3d

A_X = -59.1
A_Y = 30.68
B_X = -28.57
B_Y = 50.17
C_X = 0.0
C_Y = 50.17
P_X = 0.524
P_Y = 0.627
Q_X = -58.77
Q_Y = 0.0
EXTRUSION_DEPTH = 25.4
FILLET_RADIUS = 5.08

profile = [
    (A_X, A_Y),
    (B_X, B_Y),
    (C_X, C_Y),
    (P_X, P_Y),
    (Q_X, Q_Y),
]
profile = [(x + 29.29, y - 25.08) for x, y in profile]
solid = s3d.extrude("ParametricFilletedSolid", s3d.poly(profile, fillet=FILLET_RADIUS), EXTRUSION_DEPTH)