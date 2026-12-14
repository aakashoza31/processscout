import sand3d as s3d

X_BOTTOM = 22.07
X_INNER = 40.18
X_MID = 73.99
X_OUTER = 86.93
Y_BOTTOM = 0
Y_INNER = 67.61
Y_MID = 58.56
Y_OUTER = 106.85
Y_TOP = 130.15
EXTRUSION_DEPTH = 2500

profile = s3d.poly([
    (-X_BOTTOM, Y_BOTTOM),
    (X_BOTTOM, Y_BOTTOM),
    (X_INNER, Y_INNER),
    (X_MID, Y_MID),
    (X_OUTER, Y_OUTER),
    (0, Y_TOP),
    (-X_OUTER, Y_OUTER),
    (-X_MID, Y_MID),
    (-X_INNER, Y_INNER),
])
profile = s3d.transform(profile, y=-Y_TOP / 2)
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH, both=True)
part = s3d.at(part, z=EXTRUSION_DEPTH / 2)