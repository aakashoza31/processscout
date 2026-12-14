import sand3d as s3d

DEPTH = 19.05

# Outer boundary of the measured source sketch, in millimetres; arc entries are (midpoint, endpoint).
OUTER_SKETCH = [
    (-71.10, 39.83), s3d.arc(through=(-1.08, -81.49), to=(72.13, 37.93)),
    (64.18, 49.69), (60.72, 68.63),
    s3d.arc(through=(58.81, 109.80), to=(31.95, 141.07)),
    (24.50, 144.54), (-24.50, 144.54), (-31.95, 141.07),
    s3d.arc(through=(-58.80, 109.83), to=(-60.74, 68.69)),
    (-64.73, 49.69), (-70.54, 41.17),
    s3d.arc(through=(-70.78, 40.49), to=(-71.10, 39.83)),
]
# Inner boundary of the measured source sketch, in millimetres; it forms the profile's opening.
INNER_SKETCH = [
    (58.17, 47.24), (54.20, 69.01),
    s3d.arc(through=(53.23, 106.64), to=(29.00, 135.44)),
    (23.09, 138.19), (-23.09, 138.19), (-29.00, 135.44),
    s3d.arc(through=(-53.23, 106.63), to=(-54.19, 68.99)),
    (-58.77, 47.15), (-64.82, 38.29),
    s3d.arc(through=(-65.17, 37.49), to=(-65.56, 36.73)),
    s3d.arc(through=(-1.17, -75.14), to=(66.67, 34.67)),
    (58.17, 47.24),
]
outer_profile = s3d.poly(OUTER_SKETCH)
inner_profile = s3d.poly(INNER_SKETCH)
outer = s3d.extrude("outer", outer_profile, DEPTH, both=True)
inner = s3d.extrude("inner", inner_profile, DEPTH, both=True)
s3d.cut(outer, inner)
s3d.at(outer, y=-31.52, z=DEPTH/2)