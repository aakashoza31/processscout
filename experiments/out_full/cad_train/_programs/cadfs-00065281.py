import sand3d as s3d

OUTER_HALF_WIDTH = 20
INNER_HALF_WIDTH = 17
EXTRUSION_DEPTH = 400
EXTRUSION_OFFSET = 25

outer = s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH)
inner = s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH)
tube = s3d.extrude("SquareTube", outer, EXTRUSION_DEPTH)
s3d.cut(tube, s3d.extrude("inner cut", inner, EXTRUSION_DEPTH))
s3d.at(tube, z=0)
