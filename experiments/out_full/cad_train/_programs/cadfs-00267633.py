import sand3d as s3d
OUTER_RADIUS = 63.5
INNER_RADIUS = 50.8
OVERALL_DEPTH = 127
BORE_DEPTH = 114.3
SEGMENT_COUNT = 96
outer = s3d.cylinder("outer", OUTER_RADIUS * 2, OVERALL_DEPTH)
bore = s3d.cylinder("bore", INNER_RADIUS * 2, BORE_DEPTH)
s3d.cut(outer, bore)
