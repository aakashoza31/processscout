import sand3d as s3d

SPRUE_LENGTH = 80.0
WIDE_WIDTH = 30.0
WIDE_HEIGHT = 20.0
THROAT_WIDTH = 10.0
THROAT_HEIGHT = 8.0
REDUCTION_LENGTH = 25.0
FILLET_RADIUS = 2.0
VENT_DIAMETER = 4.0
VENT_OFFSET = 15.0

profile = s3d.poly([
    (-WIDE_WIDTH / 2, 0),
    (-WIDE_WIDTH / 2, WIDE_HEIGHT),
    s3d.spline([(-WIDE_WIDTH / 2, WIDE_HEIGHT), (-WIDE_WIDTH / 2 + THROAT_WIDTH / 4, WIDE_HEIGHT + 3 * REDUCTION_LENGTH / 4), (-THROAT_WIDTH / 2, WIDE_HEIGHT + REDUCTION_LENGTH)], tangents=((0, 1), (1, 0))),
    (THROAT_WIDTH / 2, WIDE_HEIGHT + REDUCTION_LENGTH),
    (WIDE_WIDTH / 2, WIDE_HEIGHT),
    (WIDE_WIDTH / 2, 0),
])
body = s3d.extrude("Sprue", profile, SPRUE_LENGTH)
body = s3d.at(body, rx=90, y=SPRUE_LENGTH / 2)
s3d.fillet(body, FILLET_RADIUS, edges="side")
s3d.hole(body, VENT_DIAMETER, on=s3d.Frame((0, -SPRUE_LENGTH / 2, VENT_OFFSET), normal=(0, 1, 0)))