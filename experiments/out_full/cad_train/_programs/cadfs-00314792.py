import sand3d as s3d
SIDE = 30.0
DEPTH = 18.0
CUT_LENGTH = 10.0
HOLE_RADIUS = 5.0
FILLET_RADIUS = 15.0
body = s3d.extrude("ParametricBody", s3d.poly([(-15.0, 0.0), (15.0, 0.0), (15.0, 20.0), (5.0, 30.0), s3d.arc(center=(0.0, 15.0), r=15.0, start=90, end=180), (-15.0, 10.0)]), DEPTH, both=True)
body = s3d.at(body, rx=90)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.Frame((0, 0, 15), normal=(0, 1, 0)))