import sand3d as s3d
OUTER_RADIUS = 45.72
INNER_RADIUS = 37.31
HOLE_RADIUS = 1.5875
BAR_HALF_WIDTH = 6.1
BAR_HALF_HEIGHT = 41.402
EXTRUSION_OFFSET = 25.4
THICKNESS = 5.08
CIRCLE_SEGMENTS = 192

part = s3d.extrude("ring", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(part, 2 * INNER_RADIUS)
bar = s3d.extrude("crossbar", s3d.rect(2 * BAR_HALF_WIDTH, 2 * BAR_HALF_HEIGHT), THICKNESS)
s3d.join(part, bar)
s3d.hole(part, 2 * HOLE_RADIUS)
s3d.at(part, z=EXTRUSION_OFFSET)