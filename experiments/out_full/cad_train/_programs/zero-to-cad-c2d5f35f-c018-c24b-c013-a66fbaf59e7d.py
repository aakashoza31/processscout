import sand3d as s3d

OUTER_X = 59.05
OUTER_Y = 59.98
INNER_D = 39.5
THICKNESS = 8
SLOT_WIDTH = 3.2

ring = s3d.extrude("split washer", s3d.ellipse(OUTER_X, OUTER_Y), THICKNESS)
s3d.hole(ring, INNER_D)
slot = s3d.at(s3d.box("split", SLOT_WIDTH, (OUTER_Y - INNER_D) / 2 + 2, THICKNESS + 2), y=-(OUTER_Y + INNER_D) / 4, z=-1)
s3d.cut(ring, slot)
relief = s3d.at(s3d.cylinder("edge relief", 5, THICKNESS + 2), x=0, y=-OUTER_Y / 2, z=-1)
s3d.cut(ring, relief)