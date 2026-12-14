import sand3d as s3d
OUTER_RADIUS = 20.0
INNER_RADIUS = 5.0
HEIGHT = 30.0
FILLET_RADIUS = 2.0
KNURL_TOOTH_WIDTH = 2.0
KNURL_TOOTH_HEIGHT = 4.0
KNURL_TOOTH_DEPTH = 1.0
KNURL_COUNT = 24
base = s3d.extrude("Knurled insert body", s3d.circle(OUTER_RADIUS * 2), HEIGHT)
s3d.hole(base, INNER_RADIUS * 2)
s3d.fillet(base, FILLET_RADIUS, edges="bottom")
tooth = s3d.box("knurl tooth", KNURL_TOOTH_WIDTH, KNURL_TOOTH_HEIGHT, KNURL_TOOTH_DEPTH)
teeth = s3d.at(tooth, on=s3d.ring(KNURL_COUNT, OUTER_RADIUS + KNURL_TOOTH_DEPTH / 2 - KNURL_TOOTH_DEPTH / 1000), z=HEIGHT / 2 + KNURL_TOOTH_DEPTH / 2)
s3d.join(base, teeth)