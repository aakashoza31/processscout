import sand3d as s3d

BASE_RADIUS = 56.13
INNER_CIRCLE_RADIUS = 48.83
MIDDLE_CIRCLE_RADIUS = 48.68
SMALL_CIRCLE_RADIUS = 41.37
THIN_LAYER = 0.0254
MAIN_DEPTH = 25.4

# Upper polygon outline coordinates in millimetres, rounded to 0.01.
UPPER_OUTLINE = [(-0.16, 56.38), (48.75, 28.33), (48.91, -28.05), (0.16, -56.38), (-48.75, -28.33), (-48.91, 28.05)]
# Small polygon outline coordinates in millimetres, rounded to 0.01.
SMALL_OUTLINE = [(0.35, 47.77), (41.55, 23.58), (41.20, -24.19), (-0.35, -47.77), (-41.55, -23.58), (-41.20, 24.19)]
# Main body outline coordinates in millimetres, rounded to 0.01.
BODY_OUTLINE = [(0.14, 56.56), (49.05, 28.16), (48.91, -28.40), (-0.14, -56.56), (-49.05, -28.16), (-48.91, 28.40)]

base = s3d.at(s3d.cylinder("Base", BASE_RADIUS * 2, THIN_LAYER), z=MAIN_DEPTH)
upper = s3d.at(s3d.extrude("UpperPolygon", UPPER_OUTLINE, THIN_LAYER), z=MAIN_DEPTH + THIN_LAYER)
s3d.join(base, upper)
middle = s3d.at(s3d.cylinder("MiddleCircle", MIDDLE_CIRCLE_RADIUS * 2, THIN_LAYER), z=MAIN_DEPTH + THIN_LAYER * 2)
s3d.join(base, middle)
small = s3d.at(s3d.extrude("SmallPolygon", SMALL_OUTLINE, THIN_LAYER), z=MAIN_DEPTH + THIN_LAYER * 3)
s3d.join(base, small)
body = s3d.at(s3d.extrude("MainBody", BODY_OUTLINE, MAIN_DEPTH), z=0)
