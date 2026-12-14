import sand3d as s3d

TOOTH_COUNT = 36
ROOT_RADIUS = 235.812
BODY_RADIUS = 250
TIP_RADIUS = 263.888
THICKNESS = 25

# One tooth's outline, in local radial/tangential coordinates, derived from the source tooth flanks.
TOOTH_PROFILE = [
    (235.39, -14.00),
    (249.56, -10.47),
    (247.10, -7.42),
    (253.73, -4.87),
    (263.88, -1.84),
    (263.88, 1.84),
    (253.73, 4.87),
    (247.10, 7.42),
    (249.56, 10.47),
    (235.39, 14.00),
]

gear = s3d.cylinder("Gear", ROOT_RADIUS * 2, THICKNESS)
tooth = s3d.extrude("tooth", s3d.poly(TOOTH_PROFILE), THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, 0))
s3d.join(gear, teeth)