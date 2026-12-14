import sand3d as s3d

DEPTH = 10.0

# Outline points are the source profile coordinates shifted to centre its bounding box.
OUTLINE = [
    (3.19, -0.29),
    (24.21, 10.19),
    (26.83, 11.44),
    (38.42, 17.20),
    (40.39, 18.14),
    (43.29, 19.58),
    (59.36, 27.56),
    s3d.arc(through=(20.67, 59.62), to=(-29.14, 52.96)),
    s3d.arc(through=(-51.14, 30.24), to=(-59.36, -0.30)),
    s3d.arc(through=(-47.87, -35.79), to=(-18.00, -58.14)),
    s3d.arc(through=(26.10, -57.81), to=(58.77, -28.18)),
    (3.19, -0.29),
]
part = s3d.extrude("ParametricShell", s3d.poly(OUTLINE), DEPTH)