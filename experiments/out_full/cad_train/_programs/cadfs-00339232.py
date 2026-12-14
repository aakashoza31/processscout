import sand3d as s3d
OUTER_RADIUS = 5
INNER_RADIUS = 3.1
OUTER_DEPTH = 98 + 6
BORE_DEPTH = 95 + 6
BOTTOM_THICKNESS = OUTER_DEPTH - BORE_DEPTH
SEGMENT_COUNT = 96

body = s3d.cylinder("Tube", OUTER_RADIUS * 2, OUTER_DEPTH)
s3d.hole(body, INNER_RADIUS * 2, depth=BORE_DEPTH, on=body.face("top"))