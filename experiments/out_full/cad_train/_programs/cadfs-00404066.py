import sand3d as s3d

X_LEFT = -777.17
X_RIGHT = 813.5
Y_TOP = 27.99
Y_BOTTOM = -73.61
Y_TRANSITION = -22.81
THICKNESS = 16.0

# Recentered outline coordinates in millimetres, rounded to 0.01 from the sketch.
OUTLINE = [
    (-795.34, -50.8),
    (-731.84, -50.8),
    s3d.tangent_arc((-660.2, 0.0)),
    (-249.24, 0.0),
    s3d.tangent_arc((-185.74, -50.8)),
    (185.74, -50.8),
    s3d.tangent_arc((249.24, 0.0)),
    (668.34, 0.0),
    s3d.tangent_arc((731.84, -50.8)),
    (795.34, -50.8),
    (795.34, 50.8),
    (-795.34, 50.8),
]
part = s3d.extrude("ParametricPart", s3d.poly(OUTLINE), THICKNESS)