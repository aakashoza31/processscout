import sand3d as s3d

KNOB_WIDTH = 60
KNOB_HEIGHT = 22
KNOB_THICKNESS = 10
WALL_THICKNESS = 0.8
NOTCH_WIDTH = 8
NOTCH_DEPTH = 4
FILLET_RADIUS = 2.5
CHAMFER_DISTANCE = 0.5
CENTRAL_HOLE_DIA = 5

knob = s3d.extrude("knob", s3d.rect(KNOB_WIDTH, KNOB_HEIGHT, r=FILLET_RADIUS), KNOB_THICKNESS - CHAMFER_DISTANCE)
s3d.chamfer(knob, CHAMFER_DISTANCE, edges="bottom")
knob = s3d.transform(knob, rx=90, y=KNOB_THICKNESS, z=KNOB_HEIGHT / 2)
notch_center_x = KNOB_WIDTH / 2 - WALL_THICKNESS - NOTCH_WIDTH / 2
notch = s3d.box("notch cutter", NOTCH_WIDTH, KNOB_THICKNESS + 2 * (CHAMFER_DISTANCE + 1), NOTCH_DEPTH)
notch = s3d.at(notch, x=notch_center_x, y=KNOB_THICKNESS / 2, z=KNOB_HEIGHT / 2)
s3d.cut(knob, notch)
s3d.hole(knob, CENTRAL_HOLE_DIA, on=s3d.Frame((0, KNOB_THICKNESS, KNOB_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))