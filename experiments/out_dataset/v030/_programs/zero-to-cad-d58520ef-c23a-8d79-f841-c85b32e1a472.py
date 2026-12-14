import sand3d as s3d

KNOB_RADIUS = 30.0
KNOB_HEIGHT = 25.0
SHAFT_RADIUS = 10.0
SHAFT_LENGTH = 40.0
RIB_WIDTH = 6.0
RIB_DEPTH = 4.0
RIB_HEIGHT = 20.0
RIB_COUNT = 8
SET_SCREW_RADIUS = 2.0
SET_SCREW_OFFSET = 12.0
CHAMFER_DIST = 1.0
FILLET_RADIUS = 1.5

knob = s3d.at(s3d.cylinder("knob", 2 * KNOB_RADIUS, KNOB_HEIGHT), z=SHAFT_LENGTH)
shaft = s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH)
s3d.join(knob, shaft)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), z=SHAFT_LENGTH)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, KNOB_RADIUS + RIB_DEPTH / 2))
s3d.join(knob, ribs)
s3d.hole(knob, 2 * SET_SCREW_RADIUS, on=(SET_SCREW_OFFSET, 0))
s3d.chamfer(knob, CHAMFER_DIST, edges="bottom")
s3d.fillet(knob, FILLET_RADIUS, edges="top")