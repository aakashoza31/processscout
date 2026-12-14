import sand3d as s3d

PLATE_X = 60
PLATE_Y = 30
PLATE_T = 5
PLATE_CORNER = 0.5
POST_D = 10
POST_H = 29
CAP_D = 15
CAP_H = 7
HOLE_D = 4
HOLE_SPACING = 42

plate = s3d.extrude("mounting plate", s3d.rect(PLATE_X, PLATE_Y, chamfer=PLATE_CORNER), PLATE_T)
s3d.hole(plate, HOLE_D, on=s3d.grid(2, 1, HOLE_SPACING))
post = s3d.at(s3d.cylinder("shaft", POST_D, POST_H), z=PLATE_T)
cap = s3d.at(s3d.cylinder("head", CAP_D, CAP_H), z=PLATE_T + POST_H)
s3d.join(plate, post, cap)
s3d.chamfer(plate, 0.6, edges="top")