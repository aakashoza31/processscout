import sand3d as s3d

THICKNESS = 0.762
FILLET_RADIUS = 5.08

# XY coordinates are translated sketch landmarks, rounded to 0.01 mm.
OUTLINE_LANDMARKS = [
    (-29.43, -18.04),
    (30.32, -7.45),
    (30.32, 7.29),
    (-30.32, 18.04),
    s3d.arc(through=(-25.34, 0.11), to=(-29.43, -18.04)),
]
profile = s3d.poly(OUTLINE_LANDMARKS, fillet=FILLET_RADIUS)
part = s3d.extrude("Part", profile, THICKNESS)