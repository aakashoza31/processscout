import sand3d as s3d

BASE_LEN = 80.0
BASE_WID = 60.0
BASE_THK = 6.0
BASE_FILLET = 1.5
BASE_CHAMFER = 0.5
HOLE_RAD = 2.0
HOLE_CNT = 10
HOLE_CIRCLE_R = 30.0
FRAME_OD = 70.0
FRAME_ID = 55.0
FRAME_H = 8.0

base = s3d.extrude("Base", s3d.rect(BASE_LEN, BASE_WID, r=BASE_FILLET), BASE_THK)
s3d.hole(base, HOLE_RAD * 2, on=s3d.ring(HOLE_CNT, HOLE_CIRCLE_R))
s3d.chamfer(base, BASE_CHAMFER, edges="bottom")
frame = s3d.at(s3d.tube("Frame", FRAME_OD, FRAME_ID, FRAME_H), z=BASE_THK)
s3d.join(base, frame)
