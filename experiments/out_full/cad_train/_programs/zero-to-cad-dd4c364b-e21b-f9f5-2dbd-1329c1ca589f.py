import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 50.0
BASE_THICKNESS = 8.0
SLOT_WIDTH = 30.0
SLOT_LENGTH = 70.0
EDGE_CHAMFER = 0.8

frame = s3d.extrude("Frame", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT), BASE_THICKNESS)
s3d.chamfer(frame, EDGE_CHAMFER, edges="side", angle=30)
s3d.pocket(frame, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=BASE_THICKNESS, on=frame.face("top"))