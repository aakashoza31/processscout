import sand3d as s3d

KNOB_DIAMETER = 70.0
KNOB_HEIGHT = 20.0
WALL_THICKNESS = 2.0
SET_SCREW_DIA = 3.0
COUNTERBORE_DIA = 6.0
COUNTERBORE_DEPTH = 5.0
FACE_MILL_WIDTH = 8.0
FACE_MILL_DEPTH = 4.0
SLIDE_SLOT_WIDTH = 6.0
SLIDE_SLOT_LENGTH = 30.0
CHAMFER_DIST = 0.5

knob = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
s3d.hole(knob, SET_SCREW_DIA)
s3d.hole(knob, SET_SCREW_DIA, on=knob.face("top"), csk=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))
s3d.pocket(knob, s3d.rect(FACE_MILL_WIDTH, KNOB_DIAMETER - 2 * WALL_THICKNESS), depth=FACE_MILL_DEPTH, on=knob.face("top"))
slot = s3d.box("Sliding slot cutter", KNOB_DIAMETER + 2.0, SLIDE_SLOT_WIDTH, SLIDE_SLOT_LENGTH)
s3d.cut(knob, slot)
s3d.chamfer(knob, CHAMFER_DIST, edges="top bottom", angle=30)