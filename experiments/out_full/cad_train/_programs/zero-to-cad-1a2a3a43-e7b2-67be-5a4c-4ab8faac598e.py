import sand3d as s3d

BASE_LEN = 80
BASE_WID = 60
BASE_H = 10
STEP_LEN = 40
STEP_WID = 30
STEP_H = 5
FILLET_R = 2
CHAMFER_D = 1
HOLE_D = 5
RIB_OFFSET = 10
RIB_WIDTH = 5
RIB_HEIGHT = BASE_H * 0.8
OVERLAP = 0.5
RIB_LEN = STEP_LEN
Y_OFFSET = BASE_WID / 2 - RIB_OFFSET - RIB_WIDTH / 2

base = s3d.at(s3d.extrude("Base", s3d.rect(BASE_LEN, BASE_WID, chamfer=CHAMFER_D), BASE_H), z=RIB_HEIGHT)
step = s3d.at(s3d.extrude("Step", s3d.rect(STEP_LEN, STEP_WID, r=FILLET_R), STEP_H), z=BASE_H + RIB_HEIGHT - OVERLAP)
s3d.join(base, step)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_LEN, RIB_WIDTH), RIB_HEIGHT + OVERLAP), on=[s3d.Frame((0, Y_OFFSET, 0)), s3d.Frame((0, -Y_OFFSET, 0))])
s3d.join(base, ribs)
s3d.hole(base, HOLE_D)
