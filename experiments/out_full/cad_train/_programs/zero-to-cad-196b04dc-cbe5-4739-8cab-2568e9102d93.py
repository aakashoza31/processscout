import sand3d as s3d

OUTER_D = 80
INNER_D = 50
THICKNESS = 12
SLOT_WIDTH = 1.5

washer = s3d.extrude("split washer", s3d.circle(OUTER_D), THICKNESS)
s3d.hole(washer, INNER_D)
slot = s3d.at(s3d.box("split", SLOT_WIDTH, OUTER_D / 2, THICKNESS), y=-OUTER_D / 4)
s3d.cut(washer, slot)