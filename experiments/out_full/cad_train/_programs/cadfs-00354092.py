import sand3d as s3d

HEIGHT = 6.0
INNER_BOTTOM = 0.2
INNER_TOP = 5.8
INNER_RADIUS = 5.0
TOP_RADIUS = 7.59
TOP_OUTER_RADIUS = 8.34
MAX_RADIUS = 9.79

# Rounded radius-height points describing the revolved sketch section.
OUTER_SECTION_PROFILE = [
    (5.0, 0.2),
    (5.0, 5.8),
    (5.0, 6.0),
    (7.59, 6.0),
    (8.34, 5.67),
    (9.47, 4.04),
    (7.87, 2.40),
    (9.79, 1.37),
    (8.34, 0.33),
    (7.59, 0.0),
    (5.2, 0.0),
]
s3d.revolve("RevolvedProfile", s3d.poly(OUTER_SECTION_PROFILE))