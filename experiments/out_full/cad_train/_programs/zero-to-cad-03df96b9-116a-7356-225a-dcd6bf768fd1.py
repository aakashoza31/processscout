import sand3d as s3d

BODY_D = 20
BODY_H = 39
CAP_D = 20
CAP_H = 6
CAP_FILLET = 1.8

body = s3d.cylinder("body", BODY_D, BODY_H)
cap = s3d.extrude("cap", s3d.polygon(6, CAP_D), CAP_H)
cap = s3d.at(cap, z=BODY_H)
s3d.fillet(cap, CAP_FILLET, edges="top")
s3d.fillet(cap, CAP_FILLET, edges="side")
s3d.join(body, cap)
