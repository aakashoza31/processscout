import sand3d as s3d

PROFILE_SPACING = 100.0
FILLET_RADIUS = 5.0

# Measured six-corner sketch outlines, in millimetres.
LOWER_PROFILE = [(-41.07, 119.88), (68.12, 106.86), (126.02, 13.37), (89.02, -90.19), (-15.01, -125.83), (-107.74, -66.72)]
UPPER_PROFILE = [(-383.93, 76.00), (-126.14, 370.49), (257.78, 294.49), (383.93, -76.00), (126.14, -370.49), (-257.78, -294.49)]

loft = s3d.loft("Loft", s3d.poly(LOWER_PROFILE), s3d.at(s3d.poly(UPPER_PROFILE), z=PROFILE_SPACING))