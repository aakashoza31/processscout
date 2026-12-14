import sand3d as s3d

BASE_W = 60.0
BASE_D = 30.0
BASE_T = 5.0
FIN_LEN = 80.0
FIN_H = 30.0
FIN_THK = 5.0
FIN_TAPER = 10.0
FIN_NOTCH_W = 8.0
FIN_NOTCH_H = 5.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 0.5
MOUNT_HOLE_D = 5.0
MOUNT_HOLE_EDGE = 8.0
NUM_FINS = 6
OVERLAP = 0.01
CUTTER_DEPTH = BASE_T + FIN_THK + 2.0
CUTTER_MARGIN = 1.0

base = s3d.at(s3d.box("base", BASE_W, BASE_D, BASE_T), z=0)
fin_profile = s3d.poly([(0, 0), (FIN_LEN, 0), (FIN_LEN - FIN_TAPER, FIN_H), (FIN_TAPER, FIN_H)])
fin = s3d.extrude("fin", fin_profile, FIN_THK)
notch_profile = s3d.rect(FIN_NOTCH_W, FIN_NOTCH_H)
notch = s3d.extrude("notch", notch_profile, FIN_THK + 2 * CUTTER_MARGIN)
notch = s3d.at(notch, x=FIN_LEN / 2, y=FIN_H / 2, z=-CUTTER_MARGIN)
fin = s3d.cut(fin, notch)
fins = s3d.at(fin, on=s3d.ring(NUM_FINS, 0).move(z=BASE_T / 2 - FIN_THK / 2 + OVERLAP))
s3d.join(base, fins)
px = BASE_W / 2 - MOUNT_HOLE_EDGE - MOUNT_HOLE_D / 2
py = BASE_D / 2 - MOUNT_HOLE_EDGE - MOUNT_HOLE_D / 2
s3d.hole(base, MOUNT_HOLE_D, on=[(px, py), (-px, py), (-px, -py), (px, -py)])