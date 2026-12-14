import sand3d as s3d

KNOB_RADIUS = 20.0
KNOB_HEIGHT = 30.0
CENTRAL_HOLE_DIAMETER = 10.0
HEX_POCKET_DIAMETER = 15.0
HEX_POCKET_DEPTH = 5.0
KNURL_RADIAL = 1.5
KNURL_WIDTH = 5.0
KNURL_COUNT = 12
CHAMFER_SIZE = 1.0

knob = s3d.cylinder("knob", 2 * KNOB_RADIUS, KNOB_HEIGHT)
ribs = s3d.at(s3d.box("knurl rib", KNURL_RADIAL, KNURL_WIDTH, KNOB_HEIGHT), on=s3d.ring(KNURL_COUNT, KNOB_RADIUS))
s3d.join(knob, ribs)
s3d.hole(knob, CENTRAL_HOLE_DIAMETER)
s3d.pocket(knob, s3d.polygon(6, HEX_POCKET_DIAMETER), depth=HEX_POCKET_DEPTH, on=knob.face("top"))
s3d.chamfer(knob, CHAMFER_SIZE, angle=30)
