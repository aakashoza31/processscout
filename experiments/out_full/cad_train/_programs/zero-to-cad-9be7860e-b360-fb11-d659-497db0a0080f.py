import sand3d as s3d

L = 80
H = 20
W = 30
R = 5
bevel_segments = 12

part = s3d.extrude("part", s3d.rect(L, H), W)
s3d.fillet(part, R, edges="side")