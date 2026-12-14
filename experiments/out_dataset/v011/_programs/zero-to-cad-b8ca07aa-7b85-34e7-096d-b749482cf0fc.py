import sand3d as s3d

OUTER_RADIUS = 35.0
INNER_RADIUS = 28.0
THICKNESS = 5.0
KNURL_COUNT = 24
KNURL_WIDTH = 2.0
KNURL_HEIGHT = 3.0
CHAMFER = 0.5

ring = s3d.cylinder("Knurled ring", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(ring, INNER_RADIUS * 2)
notch = s3d.box("knurl cutter", KNURL_WIDTH, KNURL_HEIGHT, THICKNESS)
frames = s3d.ring(KNURL_COUNT, OUTER_RADIUS - KNURL_HEIGHT / 2)
s3d.cut(ring, s3d.at(notch, on=frames))
s3d.chamfer(ring, CHAMFER, angle=30)