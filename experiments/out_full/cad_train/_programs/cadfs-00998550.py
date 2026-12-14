import sand3d as s3d
import math

TOP_HEIGHT = 15.42
INNER_HEIGHT = 12.92
EXTRUSION_DEPTH = 20.0
LONG_TOP_X = 21.14
OUTER_CORNER_X = 29.0
OUTER_CORNER_Y = 0.5
INNER_TIP_X = 28.79
INNER_TIP_Y = 1.6
INNER_TOP_X = 20.2
INNER_SLOPE_X = 20.64
INNER_SLOPE_Y = 12.65
NOTCH_START_X = 25.34
NOTCH_END_X = 26.67
NOTCH_HEIGHT = 1.0
OUTER_BOTTOM_X = 28.5
FILLET_RADIUS = 0.5

profile = s3d.poly([
    (0.0, TOP_HEIGHT),
    (LONG_TOP_X, TOP_HEIGHT),
    s3d.arc(center=(LONG_TOP_X, TOP_HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=math.degrees(math.atan2(15.15 - (TOP_HEIGHT - FILLET_RADIUS), 21.58 - LONG_TOP_X))),
    (INNER_TIP_X, INNER_TIP_Y),
    s3d.arc(center=(OUTER_CORNER_X - FILLET_RADIUS, OUTER_CORNER_Y), r=FILLET_RADIUS, start=math.degrees(math.atan2(INNER_TIP_Y - OUTER_CORNER_Y, INNER_TIP_X - (OUTER_CORNER_X - FILLET_RADIUS))), end=0),
    (OUTER_BOTTOM_X, 0.0),
    (NOTCH_START_X, 0.0),
    (NOTCH_START_X, NOTCH_HEIGHT),
    (NOTCH_END_X, NOTCH_HEIGHT),
    s3d.arc(center=(NOTCH_END_X, NOTCH_HEIGHT), r=FILLET_RADIUS, start=0, end=math.degrees(math.atan2(INNER_SLOPE_Y - NOTCH_HEIGHT, INNER_SLOPE_X - NOTCH_END_X))),
    (INNER_SLOPE_X, INNER_SLOPE_Y),
    s3d.arc(center=(INNER_TOP_X, INNER_HEIGHT + FILLET_RADIUS), r=FILLET_RADIUS, start=math.degrees(math.atan2(INNER_SLOPE_Y - (INNER_HEIGHT + FILLET_RADIUS), INNER_SLOPE_X - INNER_TOP_X)), end=-90),
    (0.0, INNER_HEIGHT),
])
half = s3d.extrude("half", profile, EXTRUSION_DEPTH, both=True)
other = s3d.transform(s3d.copy(half), mirror="x")
s3d.join(half, other)
s3d.transform(half, z=EXTRUSION_DEPTH / 2)