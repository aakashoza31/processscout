import sand3d as s3d
import math

GEAR_OUTER_DIAMETER = 80.0
GEAR_INNER_DIAMETER = 20.0
GEAR_THICKNESS = 15.0
TOOTH_COUNT = 24
SPLINE_HEIGHT = 3.0
SPLINE_INSET = 5.0
SPLINE_START_ANGLE = -60.0
SPLINE_END_ANGLE = 60.0
CUT_WIDTH = 4.0
CUT_HEIGHT = 6.0
CUT_DEPTH = 5.0
CUT_RADIUS_OFFSET = 6.0
CHAMFER_SIZE = 1.0

gear = s3d.cylinder("Gear", GEAR_OUTER_DIAMETER, GEAR_THICKNESS)
s3d.hole(gear, GEAR_INNER_DIAMETER)
radius = GEAR_OUTER_DIAMETER / 2 - SPLINE_INSET
spline = s3d.extrude("Raised spline", s3d.poly([s3d.arc(center=(0, 0), r=radius, start=SPLINE_START_ANGLE, end=SPLINE_END_ANGLE), (radius * math.cos(math.radians(SPLINE_END_ANGLE)), radius * math.sin(math.radians(SPLINE_END_ANGLE))), (radius * math.cos(math.radians(SPLINE_START_ANGLE)), radius * math.sin(math.radians(SPLINE_START_ANGLE)))]), SPLINE_HEIGHT)
spline = s3d.at(spline, z=GEAR_THICKNESS - 0.01)
s3d.join(gear, spline)
cutters = s3d.at(s3d.box("Cut", CUT_WIDTH, CUT_HEIGHT, CUT_DEPTH + 1.0), on=s3d.ring(TOOTH_COUNT, GEAR_OUTER_DIAMETER / 2 - CUT_RADIUS_OFFSET), z=GEAR_THICKNESS + SPLINE_HEIGHT - CUT_DEPTH)
s3d.cut(gear, cutters)