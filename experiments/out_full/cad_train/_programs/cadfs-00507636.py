import sand3d as s3d

EXTRUSION_DEPTH = 25.4

# Outline points translated from the sketch so the footprint is centred on the origin; coordinates are rounded to 0.01 mm.
CENTERED_OUTLINE = [
    (-18.09, -12.10),
    (-2.94, 20.69),
    (18.09, 10.97),
    (3.18, 4.96),
    (15.72, 1.75),
    (2.02, -3.21),
    (7.27, -12.53),
    (-2.94, -12.10),
    (0.27, -20.69),
]

s3d.extrude("ExtrudedProfile", s3d.poly(CENTERED_OUTLINE), EXTRUSION_DEPTH)