import sand3d as s3d

OUTER_HALF_WIDTH = 76.2
INNER_HALF_WIDTH = 69.85
CORNER_RADIUS = 3.175
TUBE_LENGTH = 355.6
EXTRUSION_OFFSET = 25.4

outer = s3d.extrude("Rounded square tube", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH, r=CORNER_RADIUS), TUBE_LENGTH)
inner = s3d.extrude("Tube opening", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH, r=CORNER_RADIUS), TUBE_LENGTH + 2)
inner = s3d.at(inner, z=-1)
tube = s3d.cut(outer, inner)