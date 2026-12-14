import sand3d as s3d

BODY_RADIUS = 30.0
BODY_HEIGHT = 15.0
HOLE_RADIUS = 6.0
RIB_COUNT = 12
RIB_RADIUS = 2.0
RIB_HEIGHT = 4.0
FILLET_RADIUS = 1.5
HOLE_EXTRA_DEPTH = 2.0

body = s3d.cylinder("Knob", BODY_RADIUS * 2, BODY_HEIGHT)
ribs = s3d.at(s3d.cylinder("rib", RIB_RADIUS * 2, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, BODY_RADIUS))
s3d.join(body, ribs)
s3d.hole(body, HOLE_RADIUS * 2)
s3d.soften(body, FILLET_RADIUS)