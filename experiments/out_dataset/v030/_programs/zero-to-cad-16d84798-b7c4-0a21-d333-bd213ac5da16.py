import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
THICKNESS = 10.0
HEPTAGON_DIAMETER = 8.0
HOLE_CIRCLE_RADIUS = 35.0
NUM_HEPTAGONS = 12

ring = s3d.extrude("Ring", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.hole(ring, INNER_RADIUS * 2)
cutter = s3d.extrude("heptagon cutter", s3d.polygon(7, HEPTAGON_DIAMETER), THICKNESS * 2)
cutters = s3d.at(cutter, on=s3d.ring(NUM_HEPTAGONS, HOLE_CIRCLE_RADIUS).move(z=-THICKNESS / 2))
s3d.cut(ring, cutters)