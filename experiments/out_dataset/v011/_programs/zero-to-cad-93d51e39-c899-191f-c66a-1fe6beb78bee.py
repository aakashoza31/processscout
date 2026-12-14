import sand3d as s3d

KNOB_LENGTH = 60.0
KNOB_WIDTH = 30.0
KNOB_THICKNESS = 12.0
BORE_DIAMETER = 6.0
BORE_DEPTH = KNOB_THICKNESS
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 1.0
GROOVE_SPACING = 6.0
GROOVE_COUNT = 4
CHAMFER_SIZE = 0.8

body = s3d.box("Knob", KNOB_WIDTH, KNOB_THICKNESS, KNOB_LENGTH)
s3d.chamfer(body, CHAMFER_SIZE, edges="side")
front = body.face("+Y")
center = front.move(y=KNOB_LENGTH / 2)
s3d.hole(body, BORE_DIAMETER, depth=BORE_DEPTH, on=center)
grooves = s3d.grid(GROOVE_COUNT, 1, GROOVE_SPACING, on=center)
s3d.pocket(body, s3d.rect(KNOB_WIDTH * 0 + GROOVE_WIDTH, KNOB_LENGTH / 5), depth=GROOVE_DEPTH, on=grooves)