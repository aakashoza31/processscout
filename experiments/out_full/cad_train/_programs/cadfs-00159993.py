import sand3d as s3d

OUTER_RADIUS = 5
BORE_RADIUS = 2.75
BODY_DEPTH = 200
BORE_DEPTH = 12.5
BORE_FLOOR_Z = BODY_DEPTH - BORE_DEPTH
SEGMENT_COUNT = 128

body = s3d.cylinder("ParametricCylinder", 2 * OUTER_RADIUS, BODY_DEPTH)
bore = s3d.hole(body, 2 * BORE_RADIUS, depth=BORE_DEPTH, on=(0, 0, BODY_DEPTH))
