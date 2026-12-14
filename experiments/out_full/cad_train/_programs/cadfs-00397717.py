import sand3d as s3d
OUTER_RADIUS = 50.8
PLATE_THICKNESS = 7.14
HUB_HEX_VERTEX_RADIUS = 12.76
BOLT_CIRCLE_RADIUS = 45.72
BOLT_HOLE_RADIUS = 2.159
COUNTERBORE_RADIUS = 4.7625
COUNTERBORE_DEPTH = 3.81
INNER_SLOT_RADIUS = 15.875
INNER_SLOT_OUTER_RADIUS = 22.225
OUTER_SLOT_RADIUS = 28.575
OUTER_SLOT_OUTER_RADIUS = 39.37
SPOKE_WIDTH = 6.35
SPOKE_COUNT = 3
BOOLEAN_MARGIN = 1.0
plate = s3d.cylinder("Plate", OUTER_RADIUS * 2, PLATE_THICKNESS)
inner_ring = s3d.cylinder("Inner slot cutter", INNER_SLOT_OUTER_RADIUS * 2, PLATE_THICKNESS + 2 * BOOLEAN_MARGIN)
s3d.hole(inner_ring, INNER_SLOT_RADIUS * 2)
outer_ring = s3d.cylinder("Outer slot cutter", OUTER_SLOT_OUTER_RADIUS * 2, PLATE_THICKNESS + 2 * BOOLEAN_MARGIN)
s3d.hole(outer_ring, OUTER_SLOT_RADIUS * 2)
s3d.cut(plate, inner_ring, outer_ring)
spoke_length = OUTER_SLOT_OUTER_RADIUS + SPOKE_WIDTH / 2 - (INNER_SLOT_RADIUS - SPOKE_WIDTH / 2)
spokes = s3d.at(s3d.box("Radial bridge", spoke_length, SPOKE_WIDTH, PLATE_THICKNESS), x=(OUTER_SLOT_OUTER_RADIUS + INNER_SLOT_RADIUS) / 2, on=s3d.ring(SPOKE_COUNT, 0))
s3d.join(plate, spokes)
hex_cutter = s3d.extrude("Hex hub cutter", s3d.polygon(6, HUB_HEX_VERTEX_RADIUS * 2), PLATE_THICKNESS + 2 * BOOLEAN_MARGIN, both=True)
s3d.cut(plate, hex_cutter)
s3d.hole(plate, BOLT_HOLE_RADIUS * 2, on=s3d.ring(3, BOLT_CIRCLE_RADIUS, start=30), cbore=(COUNTERBORE_RADIUS * 2, COUNTERBORE_DEPTH))