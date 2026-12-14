import sand3d as s3d

X1 = 21.41
Y1 = 41.31
X2 = 27.38
Y2 = 37.05
X3 = 26.67
Y3 = 29.75
X4 = 20.0
Y4 = 26.72
X5 = 14.03
Y5 = 30.98
X6 = 14.74
Y6 = 38.28
EXTRUSION_DEPTH = 444.5

PROFILE = s3d.poly([
    (X1 - (X2 + X5) / 2, Y1 - (Y1 + Y4) / 2),
    (X2 - (X2 + X5) / 2, Y2 - (Y1 + Y4) / 2),
    (X3 - (X2 + X5) / 2, Y3 - (Y1 + Y4) / 2),
    (X4 - (X2 + X5) / 2, Y4 - (Y1 + Y4) / 2),
    (X5 - (X2 + X5) / 2, Y5 - (Y1 + Y4) / 2),
    (X6 - (X2 + X5) / 2, Y6 - (Y1 + Y4) / 2),
])
profile_solid = s3d.extrude("ExtrudedProfile", PROFILE, EXTRUSION_DEPTH)