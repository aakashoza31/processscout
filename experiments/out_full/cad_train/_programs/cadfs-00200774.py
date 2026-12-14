import sand3d as s3d

X_LEFT = -33.63
X_STEP = 15.17
X_RIGHT = 44.81
Y_STEP = 18.67
Y_TOP = 64.65
Y_BOTTOM = -23.29
DEPTH = 47.5

profile = [(X_LEFT, Y_STEP), (X_STEP, Y_STEP), (X_STEP, Y_TOP), (X_RIGHT, Y_TOP), (X_RIGHT, Y_BOTTOM), (X_LEFT, Y_BOTTOM)]
s3d.extrude("ExtrudedProfile", s3d.poly(profile), DEPTH)