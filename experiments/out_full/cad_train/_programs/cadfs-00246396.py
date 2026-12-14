import sand3d as s3d
import math

OUTER_RADIUS = 50.0
INNER_RADIUS = 44.0
TAB_RADIUS = 52.4
THICKNESS = 8.0
FILLET_RADIUS = 2.0
TAB_HALF_ANGLE = math.degrees(math.atan2(6.82, 43.47))

ring = s3d.extrude("tabbed_ring", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
tabs = s3d.at(s3d.extrude("tabs", s3d.rect(TAB_RADIUS - OUTER_RADIUS + 1, 2 * 6.82), THICKNESS), on=s3d.ring(4, (TAB_RADIUS + OUTER_RADIUS) / 2 - 0.5))
s3d.join(ring, tabs)
s3d.hole(ring, INNER_RADIUS * 2)
s3d.fillet(ring, FILLET_RADIUS, edges="side")