import sand3d as s3d

X_A = -183.67
Y_A = -33.37
X_B = 179.34
Y_B = 53.39
Y_C = 117.14
X_D = 131.4
Y_D = 143.01
X_E = -170.69
Y_E = 63.38
X_F = -180.32
Y_F = 14.8
EXTRUDE_OFFSET = 25.4
EXTRUDE_DEPTH = 25.4
TAB_X_MIN = -133.6
TAB_X_MAX = -123.24
TAB_Y_MIN = -15.4
TAB_Y_MAX = -9.76
TAB_HEIGHT = 0.0254

body = s3d.extrude("MainPrism", s3d.poly([(X_A, Y_A), (X_B, Y_B), (X_B, Y_C), (X_D, Y_D), (X_E, Y_E), (X_F, Y_F)]), EXTRUDE_DEPTH)
s3d.at(body, z=EXTRUDE_OFFSET)
tab = s3d.extrude("AddedExtrusion", s3d.rect(TAB_X_MAX - TAB_X_MIN, TAB_Y_MAX - TAB_Y_MIN), TAB_HEIGHT)
s3d.at(tab, x=(TAB_X_MIN + TAB_X_MAX) / 2, y=(TAB_Y_MIN + TAB_Y_MAX) / 2, z=EXTRUDE_OFFSET + EXTRUDE_DEPTH)
s3d.join(body, tab)