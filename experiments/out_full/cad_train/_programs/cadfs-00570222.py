import sand3d as s3d
OUTER_HALF_WIDTH = 203.2
INNER_HALF_WIDTH = 127.0
LAYER_HEIGHT = 25.4
base = s3d.extrude("base", s3d.rect(OUTER_HALF_WIDTH * 2, OUTER_HALF_WIDTH * 2), LAYER_HEIGHT)
upper = s3d.extrude("raised", s3d.rect(INNER_HALF_WIDTH * 2, INNER_HALF_WIDTH * 2), LAYER_HEIGHT, on=s3d.Frame((0, 0, LAYER_HEIGHT)))
s3d.join(base, upper)