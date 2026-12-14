import sand3d as s3d

OUTER_RADIUS = 8.75
BORE_RADIUS = 2.65
HEIGHT = 17.5 + 3.8
NOTCH_HALF_WIDTH = 12.5
NOTCH_HALF_DEPTH = 5.5
NOTCH_DEPTH = 10.0

body = s3d.extrude("Part", s3d.circle(2 * OUTER_RADIUS), HEIGHT)
s3d.hole(body, 2 * BORE_RADIUS)
notch = s3d.at(s3d.box("notch", 2 * NOTCH_HALF_WIDTH, 2 * OUTER_RADIUS, NOTCH_DEPTH), y=NOTCH_HALF_DEPTH + OUTER_RADIUS, z=HEIGHT - NOTCH_DEPTH)
s3d.cut(body, notch)