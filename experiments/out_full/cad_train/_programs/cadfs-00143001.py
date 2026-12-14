import sand3d as s3d
LENGTH = 260.0
LOWER_STEP_X = 240.0
UPPER_STEP_X = 230.0
OVERALL_DEPTH = 70.0
STEP_HEIGHT = 25.0
SLOPE_END_Y = -10.35
EXTRUSION_DEPTH = 250.0
EXTRUSION_OFFSET = 25.0
profile = [(-130, 35), (130, 35), (130, -35), (110, -35), (110, 10.35), (100, 10.35), (100, 24.65), (-130, 5)]
solid = s3d.extrude("ParametricSolid", s3d.poly(profile), EXTRUSION_DEPTH)