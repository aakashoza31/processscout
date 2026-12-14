import sand3d as s3d

X_A = -61.08
Y_A = -34.45
X_B = -68.48
Y_B = 21.68
X_C = -8.04
Y_C = 6.58
X_D = -5.5
Y_D = -44.72
EXTRUDE_DEPTH = 25.4
EXTRUDE_OFFSET = 25.4
X_CENTER = (X_B + X_D) / 2
Y_CENTER = (Y_D + Y_B) / 2

# The outline points are expressed relative to the sketch bounding-box centre.
outline = [(X_A - X_CENTER, Y_A - Y_CENTER), (X_B - X_CENTER, Y_B - Y_CENTER), (X_C - X_CENTER, Y_C - Y_CENTER), (X_D - X_CENTER, Y_D - Y_CENTER)]
shape = s3d.extrude("ExtrudedSketch", s3d.poly(outline), EXTRUDE_DEPTH)