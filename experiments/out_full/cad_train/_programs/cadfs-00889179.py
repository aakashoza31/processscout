import sand3d as s3d

X_START = -27.68
X_END = 122.32
Y_BOTTOM = -6.92
Y_TOP = 3.38
Z_START = 25.0
EXTRUDE_DEPTH = 6.8
FILLET_RADIUS = 3.4
HOLE_RADIUS = 2.5
HOLE_Y = 0.0212

LENGTH = X_END - X_START
WIDTH = Y_TOP - Y_BOTTOM
Y_CENTER = (Y_BOTTOM + Y_TOP) / 2
Z_CENTER = Z_START + EXTRUDE_DEPTH / 2

section = s3d.rect(WIDTH, EXTRUDE_DEPTH, r=FILLET_RADIUS)
bar = s3d.extrude("rounded_bar", section, LENGTH, on=s3d.Frame((X_START, Y_CENTER, Z_CENTER), normal=(1, 0, 0)))
s3d.hole(bar, 2 * HOLE_RADIUS, on=s3d.Frame((0, HOLE_Y, Z_CENTER), normal=(1, 0, 0)))