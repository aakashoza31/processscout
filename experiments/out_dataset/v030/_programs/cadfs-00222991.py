import sand3d as s3d

HALF_WIDTH = 66.83
HALF_DEPTH = 54.25
HEIGHT = 63.5
INNER_HALF_WIDTH = 59.44
INNER_HALF_DEPTH = 44.01
NOTCH_HALF_WIDTH = 37.07
NOTCH_BOTTOM = 41.26
HOLE_RADIUS = 8.04
HOLE_HEIGHT = HEIGHT / 2
HOLE_DEPTH = 25.4

body = s3d.box("Part", 2 * HALF_WIDTH, 2 * HALF_DEPTH, HEIGHT)
opening = s3d.at(s3d.box("Interior opening", 2 * INNER_HALF_WIDTH, 2 * INNER_HALF_DEPTH, HEIGHT + 2), z=-1)
s3d.cut(body, opening)
notch = s3d.at(s3d.box("Top notch", 2 * NOTCH_HALF_WIDTH, 2 * HALF_DEPTH + 2, HEIGHT - NOTCH_BOTTOM + 1), z=NOTCH_BOTTOM)
s3d.cut(body, notch)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.bbox(body, "+X").move(z=HOLE_HEIGHT), depth=HOLE_DEPTH)