import sand3d as s3d

X_LEFT = -18.88
X_STEM_LEFT = 13.44
X_STEM_RIGHT = 32.63
X_RIGHT = 57.36
Y_BOTTOM = -28.69
Y_BAR_BOTTOM = 18.55
Y_BAR_TOP = 38.58
DEPTH = 25.4

outline = s3d.poly([
    (X_STEM_LEFT, Y_BOTTOM),
    (X_STEM_RIGHT, Y_BOTTOM),
    (X_STEM_RIGHT, Y_BAR_BOTTOM),
    (X_RIGHT, Y_BAR_BOTTOM),
    (X_RIGHT, Y_BAR_TOP),
    (X_LEFT, Y_BAR_TOP),
    (X_LEFT, Y_BAR_BOTTOM),
    (X_STEM_LEFT, Y_BAR_BOTTOM),
])
t_shape = s3d.extrude("T-shaped extrusion", outline, DEPTH)