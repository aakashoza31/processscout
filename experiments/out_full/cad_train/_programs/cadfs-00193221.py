import sand3d as s3d

OUTER_HALF_WIDTH = 17
OUTER_CORNER_RADIUS = 5
INNER_RADIUS = 12
DEPTH = 15

ring = s3d.extrude("rounded_square_ring", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH, r=OUTER_CORNER_RADIUS), DEPTH)
s3d.hole(ring, 2 * INNER_RADIUS)
