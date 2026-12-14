import sand3d as s3d

DEPTH = 12.7

# Measured XY vertices of the extruded profile, rounded to 0.01 mm.
LOWER_RUN = [(-54.98, -36.59), (-26.92, -45.88), (10.43, -45.88), (52.14, -32.23), (52.14, 9.86)]
RIGHT_RUN = [(57.07, 19.34), (57.07, 51.95), (5.50, 51.95), (-3.98, 42.66), (-22.18, 42.66)]
LEFT_RUN = [(-22.18, 14.79), (-31.85, 14.79), (-36.59, 0), (-45.50, 0), (-45.50, -17.82)]
OUTLINE = LOWER_RUN + RIGHT_RUN + LEFT_RUN
profile = s3d.poly(OUTLINE)
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
part = s3d.at(part, x=-1.045, y=-3.035)