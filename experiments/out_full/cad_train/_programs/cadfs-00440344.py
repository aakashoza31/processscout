import sand3d as s3d
import math

OUTER_RADIUS = 254.0
BODY_DEPTH = 177.8
RIM_FILLET_RADIUS = 25.4
RECESS_RADIUS = 101.6
RECESS_DEPTH = 50.8
THROUGH_HOLE_RADIUS = 12.7

wheel = s3d.cylinder("Wheel", 2 * OUTER_RADIUS, BODY_DEPTH)
s3d.soften(wheel, RIM_FILLET_RADIUS, angle=30)
s3d.pocket(wheel, s3d.circle(2 * RECESS_RADIUS), depth=RECESS_DEPTH, on=wheel.face("top"))
s3d.hole(wheel, 2 * THROUGH_HOLE_RADIUS)