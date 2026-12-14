import sand3d as s3d
OUTER_RADIUS = 24.5
INNER_RADIUS = 18.5
THICKNESS = 2.0
ENGRAVE_DEPTH = 0.3
TEXT_SIZE_A = 3.74
TEXT_SIZE_B = 4.0
ring = s3d.tube("Annular plate", OUTER_RADIUS * 2, INNER_RADIUS * 2, THICKNESS)
label_a = s3d.extrude("A2C2 engraving", s3d.text("A2C2", TEXT_SIZE_A), ENGRAVE_DEPTH)
label_a = s3d.at(label_a, x=-6.5, y=-22.87, z=THICKNESS - ENGRAVE_DEPTH)
label_b = s3d.extrude("2mm engraving", s3d.text("2mm", TEXT_SIZE_B), ENGRAVE_DEPTH)
label_b = s3d.at(label_b, x=-7.01, y=18.88, z=THICKNESS - ENGRAVE_DEPTH)
s3d.cut(ring, label_a, label_b)