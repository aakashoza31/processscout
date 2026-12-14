import sand3d as s3d

OUTER_RADIUS = 51.31
INNER_RADIUS = 49.62
CAP_RADIUS = 51.28
TUBE_DEPTH = 50
CAP_DEPTH = 5
CAP_OFFSET = TUBE_DEPTH / 2
TOTAL_HALF_DEPTH = CAP_OFFSET + CAP_DEPTH
HOLE_X_LEFT = -32.85
HOLE_X_RIGHT = 28.03
HOLE_RADIUS_LEFT = 2.55
HOLE_RADIUS_RIGHT = 2.55

body = s3d.at(s3d.tube("Body", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, TUBE_DEPTH), z=CAP_DEPTH)
top_cap = s3d.at(s3d.cylinder("Top cap", 2 * CAP_RADIUS, CAP_DEPTH), z=TUBE_DEPTH + CAP_DEPTH)
bottom_cap = s3d.cylinder("Bottom cap", 2 * CAP_RADIUS, CAP_DEPTH)
s3d.join(body, top_cap, bottom_cap)
s3d.hole(body, 2 * HOLE_RADIUS_LEFT, on=(HOLE_X_LEFT, 0), depth=2 * TOTAL_HALF_DEPTH)
s3d.hole(body, 2 * HOLE_RADIUS_RIGHT, on=(HOLE_X_RIGHT, 0), depth=2 * TOTAL_HALF_DEPTH)