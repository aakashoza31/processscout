import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
THICKNESS = 15.0
KEYSEAT_WIDTH = 8.0
KEYSEAT_DEPTH = 5.0
COUNTERBORE_DIAMETER = 12.0
CHAMFER_SIZE = 1.0

ring = s3d.extrude("Ring", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.hole(ring, COUNTERBORE_DIAMETER)
keyseat = s3d.extrude("keyseat", s3d.rect(KEYSEAT_DEPTH + CHAMFER_SIZE, KEYSEAT_WIDTH), THICKNESS, both=True)
keyseat = s3d.at(keyseat, x=OUTER_RADIUS - KEYSEAT_DEPTH / 2)
s3d.cut(ring, keyseat)
s3d.chamfer(ring, CHAMFER_SIZE, edges="top")