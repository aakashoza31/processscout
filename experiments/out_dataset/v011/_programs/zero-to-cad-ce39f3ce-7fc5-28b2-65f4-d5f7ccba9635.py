import sand3d as s3d
import math

INNER_RADIUS = 30.0
HEIGHT = 20.0
DRAFT_ANGLE_DEG = 60.0
ARC_SPAN_DEG = 90.0

outer_radius = INNER_RADIUS + HEIGHT * math.tan(math.radians(DRAFT_ANGLE_DEG))
sector = s3d.revolve("sector", [(INNER_RADIUS, 0), (INNER_RADIUS, HEIGHT), (outer_radius, HEIGHT)], angle=ARC_SPAN_DEG)
