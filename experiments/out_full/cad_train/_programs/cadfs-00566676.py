import sand3d as s3d

X_LEFT = -94.68
X_RIGHT = 95.71
Y_BASE = 0.0
Y_STEP_1 = 12.38
Y_STEP_2 = 25.14
Y_TOP = 39.69
EXTRUSION_DEPTH = 25.4

# Fitted spline coordinates, translated to centre the source sketch and rounded to 0.01 mm.
SPLINE_POINTS = [
    (95.2, 19.84),
    (86.52, 17.04),
    (55.13, 9.63),
    (46.96, 6.06),
    (-60.49, -4.66),
    (-95.2, -19.84),
]
# Endpoint directions of that fitted source spline, rounded to 0.01.
SPLINE_TANGENTS = ((-59.24, -24.14), (-111.21, -78.55))
profile = s3d.poly([
    (-95.2, -19.84),
    (95.2, -19.84),
    (95.2, Y_STEP_1 - Y_TOP / 2),
    (95.2, Y_STEP_2 - Y_TOP / 2),
    SPLINE_POINTS[0],
    s3d.spline(SPLINE_POINTS, tangents=SPLINE_TANGENTS)
])
part = s3d.extrude("Extruded profile", profile, EXTRUSION_DEPTH)