import sand3d as s3d

L = 80.0
W = 40.0
STEP_W = 10.0
STEP_H = 6.0
THK = 8.0

part = s3d.extrude("ExtrudedProfile", s3d.poly([(-L / 2, -W / 2), (L / 2, -W / 2), (L / 2, W / 2 - STEP_H), (L / 2 - STEP_W, W / 2 - STEP_H), (L / 2 - STEP_W, W / 2), (-L / 2, W / 2)]), THK)