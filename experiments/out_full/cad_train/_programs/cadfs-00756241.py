import sand3d as s3d

HALF_WIDTH = 1066.8
HALF_HEIGHT = 609.6
NOTCH_INSET = 76.2
NOTCH_TOP = 66.97
NOTCH_BOTTOM = -25.4
THICKNESS = 38.1
OFFSET_DISTANCE = 25.4

# Sketch boundary coordinates in mm, rounded to 0.01; arc entries are through-points followed by arc endpoints.
OUTLINE = [
    (-1066.8, 66.97),
    s3d.arc(through=(-946.18, 479.40), to=(-536.67, 609.6)),
    (694.34, 609.6),
    s3d.arc(through=(938.65, 483.91), to=(1066.8, 240.88)),
    (1066.8, NOTCH_TOP),
    (990.6, NOTCH_TOP),
    (990.6, NOTCH_BOTTOM),
    (1066.8, NOTCH_BOTTOM),
    (1066.8, -180.22),
    s3d.arc(through=(941.46, -470.12), to=(658.09, -609.6)),
    (-734.34, -609.6),
    s3d.arc(through=(-966.94, -455.64), to=(-1066.8, -195.20)),
    (-1066.8, NOTCH_BOTTOM),
    (-990.6, NOTCH_BOTTOM),
    (-990.6, NOTCH_TOP),
    (-1066.8, NOTCH_TOP),
]
panel = s3d.extrude("Panel", s3d.poly(OUTLINE), THICKNESS)
s3d.at(panel, x=4.762, y=-3.727, z=0)