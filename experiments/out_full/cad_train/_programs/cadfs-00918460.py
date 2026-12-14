import sand3d as s3d

X_LEFT_ARM = -28.18
X_CENTER = 0.0
X_CROSSBAR_RIGHT = 21.02
Y_ARM_HALF = 11.99
Y_LOWER = -23.97
X_STEM_LEFT = 8.17
X_STEM_RIGHT = 20.38
Y_STEM_BOTTOM = -9.73
Y_STEM_TOP = 29.73
X_CAP_LEFT = 1.91
X_CAP_RIGHT = 26.65
Y_CAP_BOTTOM = 25.19
Y_CAP_TOP = 34.27
EXTRUSION_DEPTH = 25.4

arm = s3d.at(s3d.extrude("arm", s3d.rect(X_CENTER - X_LEFT_ARM, 2 * Y_ARM_HALF), EXTRUSION_DEPTH), x=(X_LEFT_ARM + X_CENTER) / 2 + 0.77, y=0 - 5.15)
bar = s3d.at(s3d.extrude("bar", s3d.rect(2 * X_CROSSBAR_RIGHT, -Y_LOWER), EXTRUSION_DEPTH), y=Y_LOWER / 2 - 5.15)
stem = s3d.at(s3d.extrude("stem", s3d.rect(X_STEM_RIGHT - X_STEM_LEFT, Y_STEM_TOP - Y_STEM_BOTTOM), EXTRUSION_DEPTH), x=(X_STEM_LEFT + X_STEM_RIGHT) / 2 + 0.77, y=(Y_STEM_BOTTOM + Y_STEM_TOP) / 2 - 5.15)
cap = s3d.at(s3d.extrude("cap", s3d.rect(X_CAP_RIGHT - X_CAP_LEFT, Y_CAP_TOP - Y_CAP_BOTTOM), EXTRUSION_DEPTH), x=(X_CAP_LEFT + X_CAP_RIGHT) / 2 + 0.77, y=(Y_CAP_BOTTOM + Y_CAP_TOP) / 2 - 5.15)
s3d.join(arm, bar, stem, cap)