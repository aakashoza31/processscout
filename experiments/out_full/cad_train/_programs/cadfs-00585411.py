import sand3d as s3d

OUTER_HALF_WIDTH = 10
INNER_HALF_WIDTH = 8
EXTRUSION_DEPTH = 100
EXTRUSION_OFFSET = 25

square_tube = s3d.extrude("square_tube", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH), EXTRUSION_DEPTH)
s3d.pocket(square_tube, s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH), depth=EXTRUSION_DEPTH)
s3d.at(square_tube, z=0)