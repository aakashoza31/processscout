import sand3d as s3d

THICKNESS = 6.35

# Bounding-box-centred outline coordinates in millimetres, rounded to 0.01; each arc runs through its listed midpoint.
OUTLINE = [
    (42.70, 62.25),
    s3d.arc(through=(-20.44, 70.68), to=(-66.18, 26.34)),
    s3d.arc(through=(-67.90, 23.80), to=(-70.61, 22.36)),
    s3d.arc(through=(-75.28, 17.49), to=(-72.93, 11.16)),
    s3d.arc(through=(-71.02, 8.76), to=(-70.46, 5.74)),
    s3d.arc(through=(-46.20, -53.15), to=(15.07, -70.59)),
    s3d.arc(through=(18.13, -70.81), to=(20.73, -72.44)),
    s3d.arc(through=(27.29, -74.05), to=(31.59, -68.85)),
    s3d.arc(through=(32.72, -66.00), to=(35.05, -64.00)),
    s3d.arc(through=(73.92, -13.54), to=(58.40, 48.24)),
    s3d.arc(through=(57.05, 50.99), to=(57.16, 54.06)),
    s3d.arc(through=(55.28, 60.55), to=(48.63, 61.68)),
    s3d.arc(through=(45.59, 61.22), to=(42.70, 62.25)),
]
part = s3d.extrude("Extruded profile", s3d.poly(OUTLINE), THICKNESS)