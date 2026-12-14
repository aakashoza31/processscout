import sand3d as s3d

BASE_LEN = 80.0
BASE_WID = 80.0
BASE_THK = 5.0
FRAME_OUTER_LEN = 70.0
FRAME_OUTER_WID = 70.0
FRAME_INNER_LEN = 50.0
FRAME_INNER_WID = 50.0
FRAME_HEIGHT = 4.0
CHAMFER_DIST = 0.6
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 2.5
HOLE_COUNT = 12
HOLE_PATTERN_RADIUS = 22.0

total = s3d.extrude("base", s3d.rect(BASE_LEN, BASE_WID, chamfer=CHAMFER_DIST), BASE_THK)
frame = s3d.extrude("frame", s3d.rect(FRAME_OUTER_LEN, FRAME_OUTER_WID, chamfer=CHAMFER_DIST), FRAME_HEIGHT)
opening = s3d.extrude("opening", s3d.rect(FRAME_INNER_LEN, FRAME_INNER_WID, chamfer=CHAMFER_DIST), FRAME_HEIGHT)
s3d.at(frame, z=BASE_THK)
s3d.at(opening, z=BASE_THK)
s3d.cut(frame, opening)
s3d.join(total, frame)