import sand3d as s3d

CENTRAL_RADIUS = 12.7
CENTRAL_DEPTH = 114.3
LEFT_RADIUS = 7.9375
RIGHT_RADIUS = 9.0
END_DEPTH = 22.352

left_end = s3d.cylinder("left end", LEFT_RADIUS * 2, END_DEPTH)
center = s3d.at(s3d.cylinder("central section", CENTRAL_RADIUS * 2, CENTRAL_DEPTH), z=END_DEPTH)
right = s3d.at(s3d.cylinder("right end", RIGHT_RADIUS * 2, END_DEPTH), z=END_DEPTH + CENTRAL_DEPTH)
s3d.join(left_end, center, right)