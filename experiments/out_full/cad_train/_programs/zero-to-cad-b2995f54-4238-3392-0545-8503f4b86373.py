import sand3d as s3d

KNOB_DIAMETER = 60.0
KNOB_LENGTH = 30.0
LABEL_WIDTH = 30.0
LABEL_HEIGHT = 10.0
LABEL_DEPTH = 1.5
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 2.0
SHAFT_HOLE_DIAMETER = 8.0
SIDE_NOTCH_WIDTH = 5.0
SIDE_NOTCH_HEIGHT = 10.0
SIDE_NOTCH_DEPTH = 4.0

knob = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_LENGTH)
s3d.fillet(knob, FILLET_RADIUS, edges="top bottom")
s3d.hole(knob, SHAFT_HOLE_DIAMETER)
s3d.pocket(knob, s3d.rect(LABEL_WIDTH, LABEL_HEIGHT), depth=LABEL_DEPTH, on=knob.face("top"))
notch = s3d.extrude("side notch", s3d.rect(SIDE_NOTCH_WIDTH, SIDE_NOTCH_HEIGHT, chamfer=CHAMFER_SIZE), SIDE_NOTCH_DEPTH)
s3d.at(notch, x=KNOB_DIAMETER / 4, z=KNOB_LENGTH - SIDE_NOTCH_DEPTH)
s3d.cut(knob, notch)