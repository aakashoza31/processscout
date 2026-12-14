import sand3d as s3d

X_START = 11.92
X_END = 34.14
Y_BOTTOM = -12.85
Y_TOP = 9.37
EXTRUSION_DEPTH = 11.938

solid = s3d.extrude("ExtrudedRectangle", s3d.rect(X_END - X_START, Y_TOP - Y_BOTTOM), EXTRUSION_DEPTH)