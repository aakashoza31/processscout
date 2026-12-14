import sand3d as s3d
X0 = 0.0
Y0 = 0.0
X1 = -93.65
Y1 = 271.43
X2 = 306.35
Y2 = 360.32
X3 = 288.89
Y3 = 42.86
OFFSET_DISTANCE = 25.0
EXTRUSION_DEPTH = 60.0
profile = s3d.poly([(X0, Y0), (X1, Y1), (X2, Y2), (X3, Y3)])
part = s3d.extrude("ExtrudedSketch", profile, EXTRUSION_DEPTH)