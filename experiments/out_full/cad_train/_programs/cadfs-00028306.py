import sand3d as s3d

OUTER_WIDTH = 64.0
OUTER_HEIGHT = 58.0
OUTER_RADIUS = 3.0
INNER_WIDTH = 50.0
INNER_HEIGHT = 44.0
INNER_RADIUS = 1.0
THICKNESS = 3.0
EDGE_FILLET = 0.5

frame = s3d.extrude("rounded_frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=OUTER_RADIUS), THICKNESS)
opening = s3d.extrude("opening", s3d.rect(INNER_WIDTH, INNER_HEIGHT, r=INNER_RADIUS), THICKNESS)
frame = s3d.cut(frame, opening)
s3d.chamfer(frame, EDGE_FILLET, edges="top bottom")