import sand3d as s3d

WIDTH = 72
RIGHT_RUN = [(0, 60.93), (26.78, 34.13), (50.43, 0), (48.00, 0), (25.25, 32.85), (18.00, 40.10)]
LEFT_RUN = [(0, 58.10), (-18.00, 40.10), (-25.25, 32.85), (-48.00, 0), (-50.43, 0), (-26.78, 34.13)]
PROFILE = RIGHT_RUN + LEFT_RUN

part = s3d.extrude("ProfileExtrusion", s3d.poly(PROFILE), WIDTH, both=True)
s3d.at(part, rx=90)