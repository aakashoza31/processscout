import sand3d as s3d

RING_INNER_RADIUS = 25.0
RING_OUTER_RADIUS = 27.0
RING_HEIGHT = 35.0
TAB_INNER_RADIUS = RING_INNER_RADIUS
TAB_OUTER_RADIUS = 65.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 25.0
TAB_LENGTH = TAB_OUTER_RADIUS - TAB_INNER_RADIUS
TAB_CENTER_RADIUS = (TAB_INNER_RADIUS + TAB_OUTER_RADIUS) / 2.0

ring = s3d.extrude("ring", s3d.circle(2 * RING_OUTER_RADIUS), RING_HEIGHT)
s3d.hole(ring, 2 * RING_INNER_RADIUS)
tab = s3d.extrude("tab", s3d.rect(TAB_LENGTH, TAB_WIDTH), TAB_HEIGHT)
frames = s3d.ring(3, 0, start=180)
# The repeated tool is centred in its local frame, then offset along local X.
tabs = s3d.at(tab, on=s3d.ring(3, TAB_CENTER_RADIUS, start=180))
s3d.join(ring, tabs)