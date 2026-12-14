import sand3d as s3d

OUTER_MAJOR_RADIUS = 50.07
OUTER_MINOR_RADIUS = 25.58
INNER_MAJOR_RADIUS = 43.76
INNER_MINOR_RADIUS = (40.2 - 1.72) / 2
CENTER_Y = 20.96
DEPTH = 12.7

ring = s3d.extrude("EllipticalRing", s3d.ellipse(2 * OUTER_MAJOR_RADIUS, 2 * OUTER_MINOR_RADIUS), DEPTH)
opening = s3d.extrude("opening", s3d.ellipse(2 * INNER_MAJOR_RADIUS, 2 * INNER_MINOR_RADIUS), DEPTH)
s3d.cut(ring, opening)