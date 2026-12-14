import sand3d as s3d

EXTRUSION_DEPTH = 25.4

# Fitted outline control points, adjusted about the bbox centre for the spline maker's interpolation.
FITTED_OUTLINE = [(-47.65, 57.09), (-74.04, 32.86), (-78.08, 11.78), (-74.51, -17.22), (-20.74, -39.14), (62.80, -36.50), (67.25, 9.95), (58.73, 60.77)]
outline = s3d.spline(FITTED_OUTLINE, closed=True)
part = s3d.extrude("ExtrudedSpline", outline, EXTRUSION_DEPTH)
part = s3d.at(part, x=4.585, y=-12.45)