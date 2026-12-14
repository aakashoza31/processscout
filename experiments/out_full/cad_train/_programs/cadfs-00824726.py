import sand3d as s3d

EXTRUSION_DEPTH = 5.842
OFFSET_DISTANCE = 25.4

# Rounded, box-centred XY control coordinates of the closed fitted outline.
OUTLINE_POINTS = [
    (-12.90, 1.03),
    (-6.72, 21.97),
    (7.24, 22.24),
    (13.68, -1.65),
    (13.15, -20.18),
    (-13.16, -21.52),
]
outline = s3d.spline(OUTLINE_POINTS, closed=True)
part = s3d.extrude("extruded_spline", outline, EXTRUSION_DEPTH)