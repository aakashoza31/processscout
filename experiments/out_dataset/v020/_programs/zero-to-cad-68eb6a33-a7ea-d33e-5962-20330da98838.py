import sand3d as s3d

OUTER_RADIUS = 40
INNER_RADIUS = 30
WIDTH = 20
SPLIT_GAP_WIDTH = 2
SPLIT_GROOVE_DEPTH = 10
OVERLAP = 2
RING_THICKNESS = 5
RING_WIDTH = 10
HOLE_DIAMETER = 4
HOLE_PATTERN_RADIUS = OUTER_RADIUS - 5
HOLE_COUNT = 8
CHAMFER_DIST = 1

base = s3d.extrude("base", s3d.circle(OUTER_RADIUS * 2), WIDTH)
s3d.hole(base, INNER_RADIUS * 2)
slot = s3d.at(s3d.box("split slot", SPLIT_GAP_WIDTH, OUTER_RADIUS * 2, SPLIT_GROOVE_DEPTH), z=WIDTH / 2 - SPLIT_GROOVE_DEPTH / 2)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS))
inner_sleeve_radius = OUTER_RADIUS - OVERLAP
outer_sleeve_radius = inner_sleeve_radius + RING_THICKNESS
sleeve = s3d.extrude("sleeve", s3d.circle(outer_sleeve_radius * 2), RING_WIDTH)
s3d.hole(sleeve, inner_sleeve_radius * 2)
sleeve_slot = s3d.box("sleeve split slot", SPLIT_GAP_WIDTH, 2 * outer_sleeve_radius, RING_WIDTH + 2)
s3d.cut(sleeve, sleeve_slot)
s3d.at(sleeve, z=(WIDTH - RING_WIDTH) / 2)
s3d.join(base, sleeve)
