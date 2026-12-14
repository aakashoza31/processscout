import sand3d as s3d

DISC_RADIUS = 30.0
DISC_THICKNESS = 10.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = DISC_THICKNESS + 1.0
SLOT_COUNT = 6
SCREW_CLEARANCE_DIA = 3.5
SCREW_HEAD_DIA = 7.0
CHAMFER_SIZE = 0.5

part = s3d.cylinder("Knob", DISC_RADIUS * 2, DISC_THICKNESS)
slot_tool = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH)
# Six equally spaced centres on the 18 mm radius, with the source's slots kept parallel.
slot_frames = [s3d.Frame((18.0, 0, -0.5)), s3d.Frame((9.0, 15.59, -0.5)), s3d.Frame((-9.0, 15.59, -0.5)), s3d.Frame((-18.0, 0, -0.5)), s3d.Frame((-9.0, -15.59, -0.5)), s3d.Frame((9.0, -15.59, -0.5))]
s3d.cut(part, s3d.at(slot_tool, on=slot_frames))
s3d.hole(part, SCREW_CLEARANCE_DIA, csk=(SCREW_HEAD_DIA, 90.0))
s3d.chamfer(part, CHAMFER_SIZE, edges="top")