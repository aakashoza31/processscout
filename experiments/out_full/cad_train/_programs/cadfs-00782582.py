import sand3d as s3d

BASE_RADIUS = 50
BASE_DEPTH = 25
PAD_DEPTH = 25

# Left pad outline vertices in the XY sketch plane, in millimetres.
LEFT_PAD_OUTLINE_POINTS = [
    (-3.62, -12.27),
    (3.62, -0.92),
    (16.76, 1.98),
    (28.11, -5.25),
    (31.02, -18.40),
    (23.78, -29.75),
    (10.64, -32.66),
    (-0.71, -25.42),
]
# Right pad outline vertices in the XY sketch plane, in millimetres.
RIGHT_PAD_OUTLINE_POINTS = [
    (-14.10, 30.08),
    (-3.07, 30.08),
    (4.73, 22.28),
    (4.73, 11.25),
    (-3.07, 3.45),
    (-14.10, 3.45),
    (-21.90, 11.25),
    (-21.90, 22.28),
]

def pad(name, points):
    return s3d.at(s3d.extrude(name, s3d.poly(points), PAD_DEPTH), z=BASE_DEPTH)

solid = s3d.cylinder("Solid", 2 * BASE_RADIUS, BASE_DEPTH)
s3d.join(solid, pad("LeftPad", LEFT_PAD_OUTLINE_POINTS), pad("RightPad", RIGHT_PAD_OUTLINE_POINTS))