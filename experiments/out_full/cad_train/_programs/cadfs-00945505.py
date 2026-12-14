import sand3d as s3d

HALF_WIDTH = 20.0
NOTCH_HALF_WIDTH = 5.0
NOTCH_DEPTH = 5.0
CORNER_RADIUS = 5.0
LENGTH = 300.0

D = HALF_WIDTH - NOTCH_DEPTH
W = NOTCH_HALF_WIDTH
H = HALF_WIDTH
profile = s3d.poly([
    (-H, H), (-W, H), (-W, D), (W, D), (W, H),
    (H, H), (H, W), (D, W), (D, -W), (H, -W),
    (H, -H), (W, -H), (W, -D), (-W, -D), (-W, -H),
    (-H, -H), (-H, -W), (-D, -W), (-D, W), (-H, W),
])
part = s3d.extrude("Part", profile, LENGTH, both=True)
s3d.fillet(part, CORNER_RADIUS, edges="side")