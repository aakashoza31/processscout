import sand3d as s3d

OVERALL_SPAN = 35.0
ARM_WIDTH = 7.0
THICKNESS = 2.5
END_RADIUS = ARM_WIDTH / 2
END_CENTER_OFFSET = OVERALL_SPAN / 2 - END_RADIUS
CENTER_HOLE_RADIUS = 2.5
END_HOLE_RADIUS = 1.0
COUNTERSUNK_HOLE_RADIUS = 0.8
COUNTERSINK_WIDTH = 1.7
EDGE_ROUND = 0.15
INNER_HOLE_OFFSET = 8.0

horizontal = s3d.extrude("horizontal arm", s3d.rect(OVERALL_SPAN, ARM_WIDTH), THICKNESS)
vertical = s3d.extrude("vertical arm", s3d.rect(ARM_WIDTH, OVERALL_SPAN), THICKNESS)
s3d.join(horizontal, vertical)
ends = s3d.at(s3d.cylinder("arm end", 2 * END_RADIUS, THICKNESS), on=s3d.ring(4, END_CENTER_OFFSET, start=0, angle=360))
s3d.join(horizontal, ends)
s3d.hole(horizontal, 2 * CENTER_HOLE_RADIUS)
s3d.hole(horizontal, 2 * END_HOLE_RADIUS, on=s3d.ring(4, END_CENTER_OFFSET, start=0, angle=360))
s3d.hole(horizontal, 2 * COUNTERSUNK_HOLE_RADIUS, on=[(INNER_HOLE_OFFSET, 0), (-INNER_HOLE_OFFSET, 0), (0, INNER_HOLE_OFFSET), (0, -INNER_HOLE_OFFSET)])
s3d.hole(horizontal, 2 * COUNTERSUNK_HOLE_RADIUS, csk=(2 * (COUNTERSUNK_HOLE_RADIUS + COUNTERSINK_WIDTH), 90), on=[(INNER_HOLE_OFFSET, 0), (-INNER_HOLE_OFFSET, 0), (0, INNER_HOLE_OFFSET), (0, -INNER_HOLE_OFFSET)])
s3d.soften(horizontal, EDGE_ROUND, angle=30)