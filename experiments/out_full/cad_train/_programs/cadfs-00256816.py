import sand3d as s3d

LENGTH_RIGHT = 70.1
LENGTH_LEFT = 67.63
DEPTH = 25.0
HOLE_DIAMETER = 2.15
HOLE_Y = 5.45
X_CENTER = 3.47
Y_CENTER = 15.01

# Centred sketch spline control points, expressed relative to the sketch bounding-box centre.
PROFILE_GUIDE_POINTS = [
    (-71.10, 2.99),
    (-62.01, 0.77),
    (-46.76, -4.14),
    (-28.33, 8.84),
    (-3.47, 14.99),
    (18.81, 7.20),
    (27.96, -0.94),
    (47.83, -0.01),
    (62.99, 1.99),
    (70.87, -1.15),
    (66.63, -15.01),
]
profile = s3d.poly([(-71.10, -15.01), s3d.spline(PROFILE_GUIDE_POINTS), (-71.10, -15.01)])
part = s3d.extrude("Profile", profile, DEPTH)
s3d.hole(part, HOLE_DIAMETER, on=[(41.71, -9.56), (-40.72, -9.56), (-70.66, -9.56)])