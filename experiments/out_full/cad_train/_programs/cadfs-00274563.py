import sand3d as s3d

OUTER_RADIUS = 32.03
SECOND_RADIUS = 21.1
THIRD_RADIUS = 10.94
INNER_RADIUS = 5.55
OUTER_DEPTH = 12.7
SECOND_DEPTH = 25.4
THIRD_DEPTH = 38.1
INNER_DEPTH = 50.8
SEGMENT_COUNT = 128

solid = s3d.cylinder("SteppedSolid", OUTER_RADIUS * 2, OUTER_DEPTH)
second_tier = s3d.at(s3d.cylinder("second tier", SECOND_RADIUS * 2, SECOND_DEPTH - OUTER_DEPTH), z=OUTER_DEPTH)
third_tier = s3d.at(s3d.cylinder("third tier", THIRD_RADIUS * 2, THIRD_DEPTH - SECOND_DEPTH), z=SECOND_DEPTH)
inner_tier = s3d.at(s3d.cylinder("inner tier", INNER_RADIUS * 2, INNER_DEPTH - THIRD_DEPTH), z=THIRD_DEPTH)
s3d.join(solid, second_tier, third_tier, inner_tier)