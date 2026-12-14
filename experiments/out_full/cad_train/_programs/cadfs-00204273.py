import sand3d as s3d
import math

HALF_WIDTH = 50.0
BOTTOM_Y = -19.67
TOP_Y = 20.33
NOTCH_RADIUS = 35.0
REVOLVE_AXIS_X = 60.0
REVOLVE_ANGLE = 60.0

profile = s3d.poly([(REVOLVE_AXIS_X + HALF_WIDTH, 0), (REVOLVE_AXIS_X - HALF_WIDTH, 0), (REVOLVE_AXIS_X - HALF_WIDTH, TOP_Y - BOTTOM_Y), (REVOLVE_AXIS_X - NOTCH_RADIUS, TOP_Y - BOTTOM_Y), s3d.arc(center=(REVOLVE_AXIS_X, TOP_Y - BOTTOM_Y), r=NOTCH_RADIUS, start=180, end=360), (REVOLVE_AXIS_X + HALF_WIDTH, TOP_Y - BOTTOM_Y)])
part = s3d.revolve("RevolvedProfile", profile, angle=REVOLVE_ANGLE)
part = s3d.transform(part, x=-57.5, y=-47.63, mirror="x")
part = s3d.transform(part, y=0, mirror="y")
