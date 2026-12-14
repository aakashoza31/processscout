import sand3d as s3d

PROFILE_POINTS = [  # Measured profile outline points, translated by the outline's bounding-box midpoint.
    (46.50, 50.09), (66.26, 17.65), (65.34, -20.32),
    (44.03, -51.77), (9.11, -66.71), (-28.35, -60.39),
    (-56.44, -34.83), (-66.26, 1.87), (-54.67, 38.04),
    (-25.37, 62.21), (12.34, 66.71),
]
EXTRUSION_DEPTH = 100.0

s3d.extrude("ExtrudedPolygon", s3d.poly(PROFILE_POINTS), EXTRUSION_DEPTH)