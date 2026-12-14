import sand3d as s3d

BODY_HALF_WIDTH = 27.5
BODY_HALF_HEIGHT = 26.4
BODY_DEPTH = 22.5
TOP_HALF_WIDTH = 26.09
TOP_EXTENSION_START = 25.06
TOP_EXTENSION_END = 30.21
TOP_EXTENSION_DEPTH = 3.0
WING_OUTER_X = 41.08
WING_INNER_X = BODY_HALF_WIDTH
WING_HALF_HEIGHT = 10.34
WING_DEPTH = 5.0
HOLE_OFFSET = 34.29
HOLE_RADIUS = 1.5

Y_SHIFT = -(TOP_EXTENSION_END - BODY_HALF_HEIGHT) / 2
body = s3d.at(s3d.box("Part", 2 * BODY_HALF_WIDTH, 2 * BODY_HALF_HEIGHT, BODY_DEPTH), y=Y_SHIFT)
top_strip = s3d.at(s3d.box("Top extension", 2 * TOP_HALF_WIDTH, TOP_EXTENSION_END - TOP_EXTENSION_START, TOP_EXTENSION_DEPTH), y=(TOP_EXTENSION_START + TOP_EXTENSION_END) / 2 + Y_SHIFT)
body = s3d.join(body, top_strip)
wings = s3d.at(s3d.box("Side tabs", WING_OUTER_X - WING_INNER_X, 2 * WING_HALF_HEIGHT, WING_DEPTH), x=(WING_OUTER_X + WING_INNER_X) / 2, y=Y_SHIFT)
wing_other = s3d.transform(s3d.copy(wings), mirror="x")
body = s3d.join(body, wings, wing_other)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.ring(2, HOLE_OFFSET, start=0, angle=180).move(y=Y_SHIFT))