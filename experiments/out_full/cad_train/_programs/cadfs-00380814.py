import sand3d as s3d

BASE_DEPTH = 1.5875
RAISED_DEPTH = 1.5875
HOLE_DEPTH = 25.4
HOLE_RADIUS = 0.794

# Sketch control points, shifted by the outline bounding-box centre and rounded to 0.01 mm.
OUTLINE_POINTS = [(-1.50, 7.56), (12.70, -0.64), (2.85, -7.56), (-12.70, 0.40)]
STAR_POINTS = [(3.17, -2.40), (-2.17, -4.07), (-5.41, 0.50), (-2.06, 4.99), (3.24, 3.19)]
HOLE_CENTER = (-9.35, 2.52)

base = s3d.extrude("Base", s3d.spline(OUTLINE_POINTS, closed=True), BASE_DEPTH)
star = s3d.at(s3d.extrude("RaisedStar", s3d.poly(STAR_POINTS), RAISED_DEPTH), z=BASE_DEPTH)
s3d.join(base, star)
s3d.hole(base, HOLE_RADIUS * 2, on=HOLE_CENTER, depth=HOLE_DEPTH)