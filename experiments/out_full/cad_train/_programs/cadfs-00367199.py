import sand3d as s3d
OUTER_RADIUS = 80.0
INNER_RADIUS = 44.0
AXIS_RADIUS = 62.0
LOWER_HEIGHT = 0.0774
SHOULDER_HEIGHT = 4.29
CONSTRUCTION_HEIGHT = 5.11
UPPER_HEIGHT = 12.0
# Sketch profile vertices (radius, height relative to the lowest profile point), rounded to 0.01 mm.
PROFILE = [
    (77.11, 4.21),
    (62.27, 0.00),
    (61.73, 0.00),
    (46.89, 4.21),
    (46.81, 6.10),
    (61.64, 11.79),
    (62.36, 11.79),
    (77.19, 6.10),
]
washer = s3d.revolve("RevolvedWasher", s3d.poly(PROFILE))