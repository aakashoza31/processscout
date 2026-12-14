import sand3d as s3d

THICKNESS = 5.0

# OUTLINE is the sketch boundary in millimetres, rounded to 0.01; arc runs use the measured sketch midpoints.
OUTLINE = [
    (-29.44, 1.97),
    s3d.arc(through=(-11.01, -27.38), to=(22.60, -18.97)),
    (70.75, 38.41),
    s3d.arc(through=(73.56, 49.35), to=(66.79, 58.39)),
    (13.88, 94.73),
    s3d.arc(through=(-10.69, 96.58), to=(-24.47, 76.15)),
]
part = s3d.extrude("Part", s3d.poly(OUTLINE), THICKNESS)
s3d.at(part, x=-22.157, y=-34.773)