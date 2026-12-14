import sand3d as s3d
AXIS_X = -76.07
# Radial and height coordinates of the source's ten-point revolved outline, in millimetres.
RADIAL_HEIGHT_PROFILE = [(63.01, 23.50), (76.07, 58.80), (88.39, 23.50), (122.17, 19.94), (95.76, 2.41), (106.43, -28.58), (77.98, -12.32), (51.31, -32.89), (58.17, 4.70), (30.48, 23.50)]
LOWEST_PROFILE_HEIGHT = -32.89
PROFILE_ABOVE_BASE = [(radius, height - LOWEST_PROFILE_HEIGHT) for radius, height in RADIAL_HEIGHT_PROFILE]
s3d.revolve("RevolvedProfile", PROFILE_ABOVE_BASE)