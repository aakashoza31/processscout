import sand3d as s3d
DEPTH = 76.2
BACK_CHAMFER = 25.4
FRONT_CHAMFER = 43.18
# These rounded millimetre coordinates describe the centred outline, split into two runs for readability.
PROFILE = [(-31.46, 42.48), (-7.68, 51.04), (17.60, 51.04), (37.64, 35.63), (48.06, 12.61), (48.06, -12.67)] + [(37.18, -35.49), (15.30, -48.15), (-9.81, -51.04), (-44.42, -28.29), (-48.06, -4.34), (-45.17, 21.24)]
part = s3d.extrude("Part", s3d.poly(PROFILE), DEPTH)
s3d.chamfer(part, FRONT_CHAMFER, edges="bottom")