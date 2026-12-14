import sand3d as s3d

X_LEFT = -10.45
X_NECK = -4.61
X_ZERO = 0.0
X_A = 11.65
X_B = 11.54
X_C = 20.91
X_D = 25.33
X_E = 20.14
X_F = 30.52
X_G = 28.78
X_RIGHT = 89.55
Y_BOTTOM = 0.413
Y_LIP = 8.62
Y_STEP = 9.53
Y_RAMP = 9.71
Y_MID = 10.8
Y_NECK = 15.51
Y_HIGH = 17.69
Y_TOP = 20.41
EXTRUDE_OFFSET = 25.0
EXTRUDE_DEPTH = 25.0

outline = [
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_TOP),
    (X_G, Y_TOP),
    (X_G, Y_HIGH),
    (X_F, Y_MID),
    (X_E, Y_LIP),
    (X_D, Y_RAMP),
    (X_C, Y_STEP),
    (X_B, Y_STEP),
    (X_A, Y_RAMP),
    (X_ZERO, Y_LIP),
    (X_NECK, Y_NECK),
    (X_NECK, Y_TOP),
    (X_LEFT, Y_TOP),
]
profile = s3d.poly(outline)
part = s3d.extrude("ExtrudedSketch", profile, EXTRUDE_DEPTH)
s3d.at(part, z=0)