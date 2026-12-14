import sand3d as s3d

RADIUS = 40.0
DEPTH = 100.0

body = s3d.cylinder("ExtrudedCircle", 2 * RADIUS, DEPTH)
# Sketch vertices are (Y, Z) coordinates, rounded to 0.01 mm from the source sketch.
CUT_FRAME = s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
LOWER_CUT_PROFILE = [(-40.0, 0.0), (40.0, 0.0), (-41.81, 81.81)]
UPPER_CUT_PROFILE = [(-42.18, 101.95), (40.49, 19.28), (42.01, 104.27), (-43.61, 101.95)]
lower = s3d.extrude("lower_cut", s3d.poly(LOWER_CUT_PROFILE), DEPTH, both=True, on=CUT_FRAME)
upper = s3d.extrude("upper_cut", s3d.poly(UPPER_CUT_PROFILE), DEPTH, both=True, on=CUT_FRAME)
s3d.cut(body, lower, upper)