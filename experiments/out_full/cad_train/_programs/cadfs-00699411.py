import sand3d as s3d

STEP = 43.18
WIDTH = 50.8
INNER_X = 12.7
UPPER_X = 68.58
TIP_X = 114.3
SLOPE_BASE_X = 99.04
SLOPE_INNER_X = 63.5
SLOPE_HEIGHT = 53.3
NOTCH_HEIGHT = 30.48
UPPER_NOTCH_HEIGHT = 68.58
TOP_X = 50.8
TOP_HEIGHT = 86.36
EXTRUSION_DEPTH = 1270
EXTRUSION_OFFSET = 25.4

outline_a = [
    (57.15, -43.18),
    (57.15, 0),
    (6.35, 0),
    (6.35, 43.18),
    (-11.43, 43.18),
    (-11.43, 25.4),
]
outline_b = [
    (-57.15, -43.18),
    (-41.89, -43.18),
    (-6.35, 10.12),
    (-6.35, -12.7),
    (44.45, -12.7),
    (44.45, -43.18),
]
profile_solid = s3d.extrude("Extruded profile", s3d.poly(outline_a + outline_b), EXTRUSION_DEPTH)