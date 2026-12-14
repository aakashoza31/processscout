import sand3d as s3d
OUTER_RADIUS = 30
INNER_RADIUS = 25
RING_HEIGHT = 25
HOLE_RADIUS = 5
HOLE_CENTER_HEIGHT = 13.65
BOOLEAN_SEGMENTS = 128
ring = s3d.extrude("Annular body", s3d.circle(OUTER_RADIUS * 2), RING_HEIGHT)
s3d.hole(ring, INNER_RADIUS * 2)
s3d.hole(ring, HOLE_RADIUS * 2, depth=OUTER_RADIUS + INNER_RADIUS, on=s3d.Frame((0, 0, HOLE_CENTER_HEIGHT), normal=(0, 1, 0)))