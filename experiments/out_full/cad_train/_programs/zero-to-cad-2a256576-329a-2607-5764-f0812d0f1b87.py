import sand3d as s3d

OUTER_DIM = 60
THICKNESS = 10
DEPTH = 12
FILLET_RADIUS = 5
INNER_DIM = OUTER_DIM - THICKNESS

outer = s3d.rect(OUTER_DIM, OUTER_DIM, r=FILLET_RADIUS)
inner = s3d.rect(INNER_DIM, INNER_DIM, r=FILLET_RADIUS)
frame = s3d.extrude("rounded_frame", outer, DEPTH)
s3d.cut(frame, s3d.extrude("opening", inner, DEPTH))