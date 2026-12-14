import sand3d as s3d

AXIS_X = 44.69
# Meridian outline vertices (radial offset, height), rounded to 0.01 mm from the source sketch.
PROFILE = [(0, 0), (-14.99, 16.71), (-14.99, 36.70), (-8.14, 29.84), (-15.28, 48.98), (-15.28, 64.11), (11.57, 56.40), (6.48, 38.68), (11.85, 26.99), (2.83, 22.84)]

solid = s3d.revolve("RevolvedProfile", [(AXIS_X - x, height) for x, height in PROFILE])