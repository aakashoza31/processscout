import sand3d as s3d

X_LEFT = -2581.64
X_INNER = -61.64
X_SHOULDER = 918.36
X_SLOPE_TOP = 968.36
X_RIGHT = 2418.36
Y_LEFT_TOP = 1611.81
Y_NOTCH = 545.7
Y_SHOULDER_TOP = 1545.7
Y_BOTTOM = -1454.3
EXTRUSION_DEPTH = 500

x_centre = (X_LEFT + X_RIGHT) / 2
y_centre = (Y_LEFT_TOP + Y_BOTTOM) / 2
profile = s3d.poly([
    (X_LEFT - x_centre, Y_LEFT_TOP - y_centre),
    (X_INNER - x_centre, Y_LEFT_TOP - y_centre),
    (X_INNER - x_centre, Y_NOTCH - y_centre),
    (X_SHOULDER - x_centre, Y_NOTCH - y_centre),
    (X_SLOPE_TOP - x_centre, Y_SHOULDER_TOP - y_centre),
    (X_RIGHT - x_centre, Y_SHOULDER_TOP - y_centre),
    (X_RIGHT - x_centre, Y_BOTTOM - y_centre),
    (X_LEFT - x_centre, Y_BOTTOM - y_centre),
])
profile_solid = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)