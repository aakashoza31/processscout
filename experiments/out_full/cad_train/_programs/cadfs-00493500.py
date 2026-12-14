import sand3d as s3d

RING_CENTER_Y = 92.68
INNER_RADIUS = 6.0
OUTER_RADIUS = 7.5
RING_DEPTH = 2.0
FILLET_RADIUS = 0.5

ring = s3d.extrude("FilletedRing", s3d.circle(OUTER_RADIUS * 2), RING_DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)
s3d.fillet(ring, FILLET_RADIUS, edges="all")
s3d.at(ring, y=0)