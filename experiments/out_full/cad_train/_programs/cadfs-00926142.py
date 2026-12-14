import sand3d as s3d

PENTAGON_DEPTH = 10
CIRCLE_RADIUS = 25.99
CIRCLE_DEPTH = 20

# XY sketch vertices from the source, in millimetres, rounded to 0.01.
PENTAGON_OUTLINE = [(54.61, -19.01), (10.84, -56.80), (-43.77, -37.79), (-54.61, 19.01), (-10.84, 56.80)]
pentagon = s3d.extrude("pentagon", s3d.poly(PENTAGON_OUTLINE), PENTAGON_DEPTH)
circle = s3d.cylinder("circle", 2 * CIRCLE_RADIUS, CIRCLE_DEPTH)
s3d.join(pentagon, circle)
