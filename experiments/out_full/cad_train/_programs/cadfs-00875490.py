import sand3d as s3d

LENGTH = 50.0
LARGE_RADIUS = 70.0
SMALL_RADIUS = 20.0

# Sketch control points (radius, axial) and endpoint tangent vectors, rounded to 0.01 mm.
SKETCH_CURVE = [(LARGE_RADIUS, 0), (40, 20), (SMALL_RADIUS, LENGTH)]
SKETCH_TANGENTS = ((-89.58, 34.97), (-56.27, 90.90))

curve = s3d.spline(SKETCH_CURVE, tangents=SKETCH_TANGENTS)
profile = s3d.poly([(0, 0), (LARGE_RADIUS, 0), curve, (0, LENGTH)])
part = s3d.revolve("RevolvedSpline", profile)
s3d.transform(part, x=-LENGTH/2, y=0, z=LARGE_RADIUS, ry=90)