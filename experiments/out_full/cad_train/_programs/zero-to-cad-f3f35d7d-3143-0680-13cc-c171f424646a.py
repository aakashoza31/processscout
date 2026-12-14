import sand3d as s3d

OUTER_RADIUS = 30.0
HEIGHT = 45.0
SEAT_RADIUS = 12.0
SEAT_DEPTH = 10.0
SHAFT_RADIUS = 6.0
SHAFT_LENGTH = 20.0
KNURL_WIDTH = 1.5
KNURL_HEIGHT = 5.0
KNURL_COUNT = 12
FILLET_RADIUS = 1.0

body = s3d.cylinder("Body", OUTER_RADIUS * 2, HEIGHT)
s3d.hole(body, SEAT_RADIUS * 2, depth=SEAT_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))
s3d.hole(body, SHAFT_RADIUS * 2, depth=SHAFT_LENGTH, on=(0, 0, HEIGHT))
rib = s3d.at(s3d.box("rib", KNURL_WIDTH, KNURL_WIDTH, KNURL_HEIGHT), z=(HEIGHT - KNURL_HEIGHT) / 2)
ribs = s3d.at(rib, on=s3d.ring(KNURL_COUNT, OUTER_RADIUS))
s3d.join(body, ribs)
s3d.fillet(body, FILLET_RADIUS, edges="bottom")