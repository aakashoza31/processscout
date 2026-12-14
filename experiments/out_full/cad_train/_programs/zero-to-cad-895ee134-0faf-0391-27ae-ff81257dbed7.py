import sand3d as s3d

OUTER_D = 80
INNER_D = 70
BAND_H = 30
FOOT_W = 5
FOOT_D = 3
FOOT_H = 10

body = s3d.tube("collar", OUTER_D, INNER_D, BAND_H)
feet = s3d.at(s3d.box("foot", FOOT_W, FOOT_D, FOOT_H), on=s3d.ring(4, OUTER_D / 2 - FOOT_W / 2), z=-FOOT_H)
s3d.join(body, feet)
s3d.chamfer(body, 1, edges="top")