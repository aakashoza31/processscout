import sand3d as s3d

X_LEFT = -33.8
Y_LEFT = 30.03
X_LOWER_LEFT = -18.21
Y_LOWER = -14.66
X_RIGHT = 45.87
X_UPPER_RIGHT = 61.81
Y_UPPER_RIGHT = 26.91
X_TOP_RIGHT = 36.17
Y_TOP = 52.54
X_TOP_LEFT = -11.98
EXTRUDE_OFFSET = 25.4
EXTRUDE_DEPTH = 49.53

profile = s3d.poly([
    (X_LEFT - (X_LEFT + X_UPPER_RIGHT) / 2, Y_LEFT - (Y_LOWER + Y_TOP) / 2),
    (X_LOWER_LEFT - (X_LEFT + X_UPPER_RIGHT) / 2, Y_LOWER - (Y_LOWER + Y_TOP) / 2),
    (X_RIGHT - (X_LEFT + X_UPPER_RIGHT) / 2, Y_LOWER - (Y_LOWER + Y_TOP) / 2),
    (X_UPPER_RIGHT - (X_LEFT + X_UPPER_RIGHT) / 2, Y_UPPER_RIGHT - (Y_LOWER + Y_TOP) / 2),
    (X_TOP_RIGHT - (X_LEFT + X_UPPER_RIGHT) / 2, Y_TOP - (Y_LOWER + Y_TOP) / 2),
    (X_TOP_LEFT - (X_LEFT + X_UPPER_RIGHT) / 2, Y_TOP - (Y_LOWER + Y_TOP) / 2),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUDE_DEPTH)
s3d.at(part, z=0)