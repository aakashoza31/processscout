import sand3d as s3d

OUTER_RADIUS = 144.85
INNER_RADIUS = 115
THICKNESS = 3
CORNER_NOTCH_DEPTH = 3
SEGMENTS_PER_OCTANT = 8

ring = s3d.extrude("Ring", s3d.polygon(64, 2 * OUTER_RADIUS), THICKNESS, both=True)
s3d.hole(ring, 2 * INNER_RADIUS)
s3d.transform(ring, z=THICKNESS / 2)
