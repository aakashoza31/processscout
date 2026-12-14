import sand3d as s3d

X_A = -37.3
Y_A = -38.06
X_B = -22.48
Y_B = -6.35
X_C = 2.52
Y_C = -6.35
X_D = -12.3
Y_D = -38.06
EXTRUSION_DEPTH = 25
UNIFORM_SCALE = 0.5

profile = [(UNIFORM_SCALE * X_A, UNIFORM_SCALE * Y_A), (UNIFORM_SCALE * X_B, UNIFORM_SCALE * Y_B), (UNIFORM_SCALE * X_C, UNIFORM_SCALE * Y_C), (UNIFORM_SCALE * X_D, UNIFORM_SCALE * Y_D)]
part = s3d.extrude("ExtrudedProfile", s3d.poly(profile), EXTRUSION_DEPTH * UNIFORM_SCALE)
s3d.at(part, x=0.5 * (UNIFORM_SCALE * X_A + UNIFORM_SCALE * X_C), y=0.5 * (UNIFORM_SCALE * Y_A + UNIFORM_SCALE * Y_C))