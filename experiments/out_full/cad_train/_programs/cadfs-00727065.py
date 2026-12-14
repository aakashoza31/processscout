import sand3d as s3d

BASE_HEIGHT = 25.55
BASE_RADIUS_1 = 15.23
BASE_RADIUS_2 = 10.02
BASE_RADIUS_3 = 15.86
BASE_RADIUS_4 = 12.42
BASE_RADIUS_5 = 5.01
BASE_FILLET_RADIUS = 11.8
PLATE_OFFSET_A = 4.7
PLATE_OFFSET_B = 5.1
PLATE_THICKNESS_A = 3.2
PLATE_THICKNESS_B = 4.2

# Source sketch coordinates (x, z), rounded to 0.01 mm, tracing the plate outlines.
SPLINE_A = [(-2.81, 62.22), (-11.62, 52.20), (-11.02, 30.76), (-2.60, 21.14), (5.01, 21.94), (10.42, 29.56), (11.42, 44.38), (6.81, 57.21)]
SPLINE_B = [(0.20, 62.22), (10.22, 54.20), (10.82, 29.36), (3.01, 18.13), (-7.41, 23.14), (-11.82, 40.18), (-7.61, 57.01)]
# (radius, height) profile coordinates of the turned pedestal, in millimetres.
BASE_PROFILE = [(0, 0), (BASE_RADIUS_1, 0), (BASE_RADIUS_2, 7.51), (BASE_RADIUS_3, 11.57), (BASE_RADIUS_4, 21.34), (BASE_RADIUS_5, BASE_HEIGHT), (0, BASE_HEIGHT)]

base = s3d.revolve("RevolvedBase", BASE_PROFILE)
s3d.soften(base, min(BASE_FILLET_RADIUS, 2.0), angle=30)

plate_a = s3d.extrude("First spline extrusion", s3d.spline(SPLINE_A, closed=True), PLATE_THICKNESS_A, both=True)
plate_a = s3d.transform(plate_a, x=0.201, y=PLATE_OFFSET_A, rx=90)
s3d.fillet(plate_a, 0.45)

plate_b = s3d.extrude("Second spline extrusion", s3d.spline(SPLINE_B, closed=True), PLATE_THICKNESS_B, both=True)
plate_b = s3d.transform(plate_b, x=0.201, y=-PLATE_OFFSET_B, rx=90)
s3d.fillet(plate_b, 0.45)
s3d.join(base, plate_a, plate_b)