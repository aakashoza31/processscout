import sand3d as s3d

VL = 70
HL = 60
THK = 30
W = 30
R = 5

outline = [(-HL / 2, -VL / 2), (-HL / 2, VL / 2), (-HL / 2 + THK, VL / 2), (-HL / 2 + THK, -VL / 2 + THK), (HL / 2, -VL / 2 + THK), (HL / 2, -VL / 2)]
part = s3d.extrude("Filleted L", s3d.poly(outline), W)
s3d.fillet(part, R, edges="side")