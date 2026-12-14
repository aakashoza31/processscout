import sand3d as s3d

BASE_LEN = 80.0
BASE_WID = 60.0
BASE_THK = 5.0
FRAME_HEIGHT = 8.0
FRAME_MARGIN = 5.0
NOTCH_WIDTH = 10.0
NOTCH_HEIGHT = 12.0
CHAMFER_DIST = 0.8
SCREW_DIA = 3.0
COUNTERSINK_DIA = 5.0
HOLE_MARGIN_FACTOR = 0.1

INNER_LEN = BASE_LEN - 2 * FRAME_MARGIN
INNER_WID = BASE_WID - 2 * FRAME_MARGIN

part = s3d.extrude("Part", s3d.rect(BASE_LEN, BASE_WID), BASE_THK)
s3d.chamfer(part, CHAMFER_DIST, edges="all")
frame = s3d.extrude("Frame", s3d.rect(BASE_LEN, BASE_WID), FRAME_HEIGHT, on=part.face("top"))
s3d.join(part, frame)
s3d.pocket(part, s3d.rect(INNER_LEN, INNER_WID), depth=BASE_THK + FRAME_HEIGHT, on=part.face("top"))