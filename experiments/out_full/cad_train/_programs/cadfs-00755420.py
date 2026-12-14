import sand3d as s3d

EXTRUSION_DEPTH = 25.4

# Centred Catmull-Rom fit points, translated from the source sketch bounds.
profile = s3d.spline([
    (-46.64, 4.41),
    (-49.13, -7.92),
    (-31.70, -34.97),
    (19.18, -33.83),
    (49.33, 0.87),
    (31.07, 31.27),
    (24.44, 33.78),
    (12.27, 39.12),
    (-7.64, 31.99),
    (-40.83, 26.00),
], closed=True)
solid = s3d.extrude("ExtrudedSplineSolid", profile, EXTRUSION_DEPTH)