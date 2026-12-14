import sand3d as s3d

END_SPACING_HALF = 10.0
END_RADIUS = 5.0
HOLE_RADIUS = 2.0
BRIDGE_HALF_LENGTH = 6.0
BRIDGE_HALF_WIDTH = 3.0
THICKNESS = 0.5
OFFSET_DISTANCE = 25.0
Z_CENTER = OFFSET_DISTANCE

left = s3d.extrude("left end", s3d.circle(2 * END_RADIUS), THICKNESS)
right = s3d.extrude("right end", s3d.circle(2 * END_RADIUS), THICKNESS)
bridge = s3d.extrude("bridge", s3d.rect(2 * BRIDGE_HALF_LENGTH, 2 * BRIDGE_HALF_WIDTH), THICKNESS)
s3d.at(left, x=-END_SPACING_HALF)
s3d.at(right, x=END_SPACING_HALF)
link = s3d.join(left, right, bridge)
s3d.hole(link, 2 * HOLE_RADIUS, on=[(-END_SPACING_HALF, 0), (END_SPACING_HALF, 0)])