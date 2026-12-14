import sand3d as s3d

END_X = 72.5
SHOULDER_X = 37.5
END_HEIGHT = 4.0
TOP_HEIGHT = 14.0
WIDTH = 35.0
TRANSITION_RADIUS = 10.0
UNDERSIDE_RISE = 10.0
HOLE_CENTER_X = 57.07
HOLE_RADIUS = 4.25
HOLE_COUNT = 2
HOLE_DEPTH = 25.0
BEVEL_WIDTH = 0.6

# Samples follow the elliptical underside, from right shoulder through the crown to the left shoulder.
underside_points = [(37.5, 0), (26.52, 6.61), (13.26, 9.35), (0, 10), (-13.26, 9.35), (-26.52, 6.61), (-37.5, 0)]

body = s3d.extrude("parametric_bridge", s3d.poly([
    (-END_X, END_HEIGHT),
    (-SHOULDER_X, END_HEIGHT),
    s3d.arc(center=(-(SHOULDER_X - TRANSITION_RADIUS), END_HEIGHT), r=TRANSITION_RADIUS, start=180, end=90),
    (SHOULDER_X, TOP_HEIGHT),
    s3d.arc(center=(SHOULDER_X - TRANSITION_RADIUS, END_HEIGHT), r=TRANSITION_RADIUS, start=90, end=0),
    (END_X, END_HEIGHT),
    (END_X, 0),
    (SHOULDER_X, 0),
    s3d.spline(underside_points, tangents=((0, 1), (0, -1))),
    (-END_X, 0),
]), WIDTH)
body = s3d.at(body, y=-TOP_HEIGHT / 2)
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=[s3d.Frame((HOLE_CENTER_X, END_HEIGHT / 2 - TOP_HEIGHT / 2, WIDTH / 2), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((-HOLE_CENTER_X, END_HEIGHT / 2 - TOP_HEIGHT / 2, WIDTH / 2), normal=(0, 1, 0), up=(0, 0, 1))])
s3d.chamfer(body, BEVEL_WIDTH, angle=30)