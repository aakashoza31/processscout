import sand3d as s3d
import math

CAP_DIAM = 60.0
CAP_HEIGHT = 30.0
WALL_THICK = 5.0
RIDGE_H = 4.0
RIDGE_W = 8.0
BORE_DIAM = 15.0
CHAMFER_ANGLE = 30.0
CHAMFER_REF = 2.0

chamfer_dist = CHAMFER_REF * math.tan(math.radians(CHAMFER_ANGLE))
body = s3d.cylinder("Cap", CAP_DIAM, CAP_HEIGHT - RIDGE_H)
cavity = s3d.cylinder("Body cavity", CAP_DIAM - 2 * WALL_THICK, CAP_HEIGHT - RIDGE_H)
s3d.cut(body, cavity)
flange = s3d.tube("Bottom ridge", CAP_DIAM + 2 * RIDGE_W, CAP_DIAM, RIDGE_H)
s3d.join(body, flange)
s3d.chamfer(body, chamfer_dist, angle=CHAMFER_ANGLE)

rib_thick = WALL_THICK / 2
rib_len = CAP_DIAM - 2 * WALL_THICK
rib_height = CAP_HEIGHT - RIDGE_H - 5.0
rib = s3d.box("Rib", rib_len, rib_thick, rib_height)
rib = s3d.at(rib, z=0)
rib2 = s3d.at(s3d.copy(rib), rz=90)
s3d.join(body, rib, rib2)