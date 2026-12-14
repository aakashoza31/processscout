import sand3d as s3d

LOFT_LENGTH = 1250
# Rounded to 0.01 mm: fitted cross-section control points from the source.
PROFILE_A = [(0, 1000), (1060.00, 662.50), (1517.60, 506.84), (1600, 0), (1517.60, -506.84), (750, -1000), (-750, -1000), (-1517.60, -506.84), (-1600, 0), (-1517.60, 506.84), (-1060.00, 662.50)]
PROFILE_B = [(0, 900), (811.53, 584.30), (1162.87, 458.52), (1250, 0), (1162.87, -458.52), (435.89, -900), (-435.89, -900), (-1162.87, -458.52), (-1250, 0), (-1162.87, 458.52), (-811.53, 584.30)]

SECTION_A = s3d.at(s3d.spline(PROFILE_A, closed=True), on=s3d.Frame((0, 44.85, 0)))
SECTION_B = s3d.at(s3d.spline(PROFILE_B, closed=True), on=s3d.Frame((0, 44.85, LOFT_LENGTH)))
s3d.loft("Loft", SECTION_A, SECTION_B)