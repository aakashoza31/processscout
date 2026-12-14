import sand3d as s3d

X_A = -112.97
Y_A = 0
X_B = -117.41
Y_B = 55.49
X_C = 59.0
Y_C = 47.52
X_D = 59.0
Y_D = -51.48
EXTRUSION_DEPTH = 105.07

PROFILE = s3d.poly([(X_A, Y_A), (X_B, Y_B), (X_C, Y_C), (X_D, Y_D)])
PART = s3d.extrude("ExtrudedSketch", PROFILE, EXTRUSION_DEPTH)