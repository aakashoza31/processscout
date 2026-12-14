import sand3d as s3d

DEPTH = 1447.8
PROFILE_POINTS = [(-11.89, -143.03), (0.0, -18.75), (0.0, 18.75), (-7.95, 58.75), (-15.82, 57.97), (-14.94, -92.03), (-11.84, -12.03), (-3.94, -12.03), (-3.94, -18.53), (-10.97, -91.82), (-15.83, -142.60)]

PROFILE = [(y + 7.915, z + 143.026) for y, z in PROFILE_POINTS]
FEATURE = s3d.extrude("Feature", s3d.poly(PROFILE), DEPTH, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))