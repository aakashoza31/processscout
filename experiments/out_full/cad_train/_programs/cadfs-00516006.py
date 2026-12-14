import sand3d as s3d

OUTER_RADIUS = 23.5
OUTER_DEPTH = 74 + 3.4 + 3.4
TOP_COUNTERBORE_RADIUS = 21.5
TOP_COUNTERBORE_DEPTH = 3.4
INNER_RADIUS = 21.0
BOTTOM_RECESS_RADIUS = 15.425
BOTTOM_RECESS_DEPTH = 3.5
THROUGH_RADIUS = 14.25

body = s3d.cylinder("Body", OUTER_RADIUS * 2, OUTER_DEPTH)
s3d.hole(body, THROUGH_RADIUS * 2)
# The broad inner relief opens from the top, leaving a thin outer wall.
relief = s3d.cylinder("InnerRelief", INNER_RADIUS * 2, OUTER_DEPTH - BOTTOM_RECESS_DEPTH - 2)
s3d.at(relief, z=BOTTOM_RECESS_DEPTH + 2)
s3d.cut(body, relief)
# Counterbore at the top and recess at the base.
s3d.pocket(body, s3d.circle(TOP_COUNTERBORE_RADIUS * 2), depth=TOP_COUNTERBORE_DEPTH, on=body.face("top"))
s3d.pocket(body, s3d.circle(BOTTOM_RECESS_RADIUS * 2), depth=BOTTOM_RECESS_DEPTH, on=body.face("bottom"))