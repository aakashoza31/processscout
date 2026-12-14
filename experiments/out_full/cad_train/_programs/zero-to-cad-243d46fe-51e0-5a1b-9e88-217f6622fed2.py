import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 25.0
RING_HEIGHT = 10.0
GROOVE_DEPTH = 2.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
RIB_COUNT = 12

ring = s3d.extrude("Ring", s3d.circle(2 * OUTER_RADIUS), RING_HEIGHT)
s3d.hole(ring, 2 * INNER_RADIUS)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, OUTER_RADIUS - RIB_WIDTH / 2), z=RING_HEIGHT)
s3d.join(ring, ribs)