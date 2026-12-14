import sand3d as s3d

X0 = 0.0
X0_LEFT = -7.42
Y0_TOP = 15.34
X1_LEFT = -24.53
X1_RIGHT = -55.8
Y1_TOP = 59.64
Y2_BOTTOM = 37.79
Y2_TOP = 49.6
X3_LEFT = -35.72
X3_RIGHT = 8.12
Y3_BOTTOM = 29.82
Y3_TOP = 43.69
X4_LEFT = -16.98
X4_RIGHT = 13.43
Y4_BOTTOM = -11.66
Y4_TOP = 21.85
X5_LEFT = -37.35
X5_RIGHT = -7.38
Y5_BOTTOM = -25.39
Y5_TOP = 9.89
DEPTH = 32.84
DRAFT_ANGLE = 5.0

X_CENTER = (X1_RIGHT + X4_RIGHT) / 2
Y_CENTER = (Y5_BOTTOM + Y1_TOP) / 2

region_0 = s3d.at(s3d.extrude("SketchRegion_0", s3d.rect(X0 - X0_LEFT, Y0_TOP), DEPTH), x=(X0_LEFT + X0) / 2 - X_CENTER, y=Y0_TOP / 2 - Y_CENTER)
region_1 = s3d.at(s3d.extrude("SketchRegion_1", s3d.rect(X1_LEFT - X1_RIGHT, Y1_TOP), DEPTH), x=(X1_RIGHT + X1_LEFT) / 2 - X_CENTER, y=Y1_TOP / 2 - Y_CENTER)
region_2 = s3d.at(s3d.extrude("SketchRegion_2", s3d.rect(X0 - X1_LEFT, Y2_TOP - Y2_BOTTOM), DEPTH), x=(X1_LEFT + X0) / 2 - X_CENTER, y=(Y2_BOTTOM + Y2_TOP) / 2 - Y_CENTER)
region_3 = s3d.at(s3d.extrude("SketchRegion_3", s3d.rect(X3_RIGHT - X3_LEFT, Y3_TOP - Y3_BOTTOM), DEPTH), x=(X3_LEFT + X3_RIGHT) / 2 - X_CENTER, y=(Y3_BOTTOM + Y3_TOP) / 2 - Y_CENTER)
region_4 = s3d.at(s3d.extrude("SketchRegion_4", s3d.rect(X4_RIGHT - X4_LEFT, Y4_TOP - Y4_BOTTOM), DEPTH), x=(X4_LEFT + X4_RIGHT) / 2 - X_CENTER, y=(Y4_BOTTOM + Y4_TOP) / 2 - Y_CENTER)
region_5 = s3d.at(s3d.extrude("SketchRegion_5", s3d.rect(X5_RIGHT - X5_LEFT, Y5_TOP - Y5_BOTTOM), DEPTH), x=(X5_LEFT + X5_RIGHT) / 2 - X_CENTER, y=(Y5_BOTTOM + Y5_TOP) / 2 - Y_CENTER)

s3d.join(region_0, region_1, region_2, region_3, region_4, region_5)