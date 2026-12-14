import sand3d as s3d

X_BACK = -50.0
X_BACK_RISE = 0.3
X_SLOPE_END = -47.39
X_ARC_START = -2.0
X_ARC_END = -1.0
X_FRONT = 0.0
Y_BOTTOM = 0.0
Y_BACK_RISE = 0.3
Y_FLAT = 1.0
Y_ARC_END = 2.0
Y_TOP = 10.0
EXTRUSION_DEPTH = 88.0
ARC_RADIUS = Y_ARC_END - Y_FLAT

profile = s3d.poly([
    (X_BACK + 25, Y_BOTTOM - 5),
    (X_BACK + 25, Y_BACK_RISE - 5),
    (X_SLOPE_END + 25, Y_FLAT - 5),
    (X_ARC_START + 25, Y_FLAT - 5),
    s3d.arc(center=(X_ARC_START + 25, Y_ARC_END - 5), r=ARC_RADIUS, start=-90, end=0),
    (X_FRONT + 25, Y_TOP - 5),
    (X_FRONT + 25, Y_BOTTOM - 5),
])
s3d.extrude("ParametricExtrudedProfile", profile, EXTRUSION_DEPTH)