import sand3d as s3d
OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
CLIP_HEIGHT = 40.0
KNURL_DEPTH = 2.0
KNURL_WIDTH = 1.0
KNURL_HEIGHT = 5.0
KNURL_COUNT = 24
THROUGH_HOLE_DIAMETER = 10.0
CHAMFER_SIZE = 1.0
BODY_HEIGHT = CLIP_HEIGHT * 0.2
body = s3d.extrude("body", s3d.circle(2 * OUTER_RADIUS), BODY_HEIGHT)
s3d.hole(body, 2 * INNER_RADIUS)
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom", angle=30)
tooth = s3d.at(s3d.box("knurl", KNURL_DEPTH, KNURL_WIDTH, KNURL_HEIGHT), z=BODY_HEIGHT / 2 - KNURL_HEIGHT / 2)
teeth = s3d.at(tooth, on=s3d.ring(KNURL_COUNT, OUTER_RADIUS))
s3d.join(body, teeth)
