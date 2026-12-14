import sand3d as s3d

OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 4.0
INNER_FILLET_RADIUS = 2.0
TAP_DIAMETER = 6.0
TAP_DEPTH = 12.0
KNURL_DIAMETER = 6.0
KNURL_HEIGHT = 3.0
KNURL_COUNT = 20

cap = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
s3d.shell(cap, WALL_THICKNESS, open=None)
s3d.fillet(cap, INNER_FILLET_RADIUS, edges="all")
s3d.hole(cap, TAP_DIAMETER, depth=TAP_DEPTH)
knurls = s3d.at(s3d.cylinder("Knurl", KNURL_DIAMETER, KNURL_HEIGHT), on=s3d.ring(KNURL_COUNT, OUTER_DIAMETER / 2 + KNURL_HEIGHT / 2), z=CAP_HEIGHT / 2)
s3d.join(cap, knurls)