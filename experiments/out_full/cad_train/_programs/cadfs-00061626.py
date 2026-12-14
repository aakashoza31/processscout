import sand3d as s3d

OUTER_RADIUS = 15.0
INNER_RADIUS = 10.5
PLATE_THICKNESS = 1.5
LOWER_DEPTH = 5.5
GROOVE_INNER_RADIUS = 12.1
GROOVE_OUTER_RADIUS = 13.6
GROOVE_DEPTH = 3.5
BORE_RADIUS = 2.05
TOOTH_COUNT = 12

body = s3d.cylinder("body", 2 * INNER_RADIUS, LOWER_DEPTH)
teeth = s3d.at(s3d.box("tooth", OUTER_RADIUS - INNER_RADIUS, 2 * OUTER_RADIUS * 3.14 * 6 / 360, LOWER_DEPTH), x=(OUTER_RADIUS + INNER_RADIUS) / 2, on=s3d.ring(TOOTH_COUNT, 0))
s3d.join(body, teeth)
plate = s3d.at(s3d.cylinder("plate", 2 * OUTER_RADIUS, PLATE_THICKNESS), z=LOWER_DEPTH)
s3d.join(body, plate)
groove = s3d.tube("groove", 2 * GROOVE_OUTER_RADIUS, 2 * GROOVE_INNER_RADIUS, GROOVE_DEPTH)
s3d.cut(body, groove)
s3d.hole(body, 2 * BORE_RADIUS)
