import sand3d as s3d

P0_X = 0.0
P0_Y = 0.0
P1_X = -48.48
P1_Y = 16.21
P2_X = -27.83
P2_Y = 45.76
P3_X = -3.73
P3_Y = 21.95
LOFT_DEPTH = 110.0

X_SHIFT = -(min(P0_X, P1_X, P2_X, P3_X) + max(P0_X, P1_X, P2_X, P3_X)) / 2
Y_SHIFT = -(min(P0_Y, P1_Y, P2_Y, P3_Y) + max(P0_Y, P1_Y, P2_Y, P3_Y)) / 2
base = s3d.poly([(P0_X + X_SHIFT, P0_Y + Y_SHIFT), (P1_X + X_SHIFT, P1_Y + Y_SHIFT), (P2_X + X_SHIFT, P2_Y + Y_SHIFT), (P3_X + X_SHIFT, P3_Y + Y_SHIFT)])
# Near-point upper cap: a 0.02 mm square approximates the source's single apex.
APEX_CAP = [(X_SHIFT - 0.01, Y_SHIFT - 0.01), (X_SHIFT + 0.01, Y_SHIFT - 0.01), (X_SHIFT + 0.01, Y_SHIFT + 0.01), (X_SHIFT - 0.01, Y_SHIFT + 0.01)]
tip = s3d.poly(APEX_CAP)
loft = s3d.loft("Loft", s3d.at(base, z=0), s3d.at(tip, z=LOFT_DEPTH))