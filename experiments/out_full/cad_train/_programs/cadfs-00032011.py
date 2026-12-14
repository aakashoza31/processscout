import sand3d as s3d

RADIUS = 20.96
HALF_WIDTH = 70
OUTER_WIDTH = 75
NOTCH_HEIGHT = 8
NOTCH_DEPTH = 5
NOTCH_COUNT = 10
BOTTOM_Y = -80
THICKNESS = 5
CUT_WIDTH = 2
CUT_HEIGHT = 2

# The repeated stepped profile is expressed with points as outline coordinates.
profile = s3d.poly([
    (RADIUS, 0), (HALF_WIDTH, 0),
    (HALF_WIDTH, -5), (OUTER_WIDTH, -5), (OUTER_WIDTH, -8), (HALF_WIDTH, -8),
    (HALF_WIDTH, -13), (OUTER_WIDTH, -13), (OUTER_WIDTH, -16), (HALF_WIDTH, -16),
    (HALF_WIDTH, -21), (OUTER_WIDTH, -21), (OUTER_WIDTH, -24), (HALF_WIDTH, -24),
    (HALF_WIDTH, -29), (OUTER_WIDTH, -29), (OUTER_WIDTH, -32), (HALF_WIDTH, -32),
    (HALF_WIDTH, -37), (OUTER_WIDTH, -37), (OUTER_WIDTH, -40), (HALF_WIDTH, -40),
    (HALF_WIDTH, -45), (OUTER_WIDTH, -45), (OUTER_WIDTH, -48), (HALF_WIDTH, -48),
    (HALF_WIDTH, -53), (OUTER_WIDTH, -53), (OUTER_WIDTH, -56), (HALF_WIDTH, -56),
    (HALF_WIDTH, -61), (OUTER_WIDTH, -61), (OUTER_WIDTH, -64), (HALF_WIDTH, -64),
    (HALF_WIDTH, -69), (OUTER_WIDTH, -69), (OUTER_WIDTH, -72), (HALF_WIDTH, -72),
    (HALF_WIDTH, -77), (OUTER_WIDTH, -77), (OUTER_WIDTH, -80), (HALF_WIDTH, -80),
    (HALF_WIDTH, BOTTOM_Y), (-HALF_WIDTH, BOTTOM_Y),
    (-OUTER_WIDTH, -80), (-OUTER_WIDTH, -77), (-HALF_WIDTH, -77), (-HALF_WIDTH, -72),
    (-OUTER_WIDTH, -72), (-OUTER_WIDTH, -69), (-HALF_WIDTH, -69), (-HALF_WIDTH, -64),
    (-OUTER_WIDTH, -64), (-OUTER_WIDTH, -61), (-HALF_WIDTH, -61), (-HALF_WIDTH, -56),
    (-OUTER_WIDTH, -56), (-OUTER_WIDTH, -53), (-HALF_WIDTH, -53), (-HALF_WIDTH, -48),
    (-OUTER_WIDTH, -48), (-OUTER_WIDTH, -45), (-HALF_WIDTH, -45), (-HALF_WIDTH, -40),
    (-OUTER_WIDTH, -40), (-OUTER_WIDTH, -37), (-HALF_WIDTH, -37), (-HALF_WIDTH, -32),
    (-OUTER_WIDTH, -32), (-OUTER_WIDTH, -29), (-HALF_WIDTH, -29), (-HALF_WIDTH, -24),
    (-OUTER_WIDTH, -24), (-OUTER_WIDTH, -21), (-HALF_WIDTH, -21), (-HALF_WIDTH, -16),
    (-OUTER_WIDTH, -16), (-OUTER_WIDTH, -13), (-HALF_WIDTH, -13), (-HALF_WIDTH, -8),
    (-OUTER_WIDTH, -8), (-OUTER_WIDTH, -5), (-HALF_WIDTH, -5), (-HALF_WIDTH, 0),
    (-RADIUS, 0),
    s3d.arc(center=(0, 0), r=RADIUS, start=180, end=360)
])
panel = s3d.extrude("Panel", profile, THICKNESS)
# The source cutter intersects the lower boundary at x=74..76, y=-78..-76, z=-1..1.
s3d.pocket(panel, s3d.rect(CUT_WIDTH, CUT_HEIGHT), depth=1, on=s3d.Frame((OUTER_WIDTH, BOTTOM_Y + 3, 0)))