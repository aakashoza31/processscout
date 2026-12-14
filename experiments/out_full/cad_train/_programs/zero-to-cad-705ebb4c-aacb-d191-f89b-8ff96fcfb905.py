import sand3d as s3d

NUT_THICKNESS = 12.0
OUTER_RADIUS = 30.0
CHAMFER_SIZE = 0.8
BOLT_HOLE_DIAMETER = 10.0
PROFILE_FIRST_HALF = [(30, 0), (25, 10), (20, 20), (15, 30), (0, 30), (-15, 30), (-20, 20), (-25, 10)]
PROFILE_SECOND_HALF = [(-30, 0), (-25, -10), (-20, -20), (-15, -30), (0, -30), (15, -30), (20, -20), (25, -10)]

profile = s3d.spline(PROFILE_FIRST_HALF + PROFILE_SECOND_HALF, closed=True)
nut = s3d.extrude("Nut", profile, NUT_THICKNESS)
s3d.chamfer(nut, CHAMFER_SIZE, angle=30)
s3d.hole(nut, BOLT_HOLE_DIAMETER)