import sand3d as s3d

WIDTH = 609.6
HEIGHT = 2133.6
FRAME_WIDTH = 3.175
EXTRUSION_DEPTH = 101.6
EXTRUSION_OFFSET = 25.4

outer = s3d.extrude("Outer", s3d.rect(WIDTH, HEIGHT), EXTRUSION_DEPTH)
inner = s3d.extrude("Inner", s3d.rect(WIDTH - 2 * FRAME_WIDTH, HEIGHT - 2 * FRAME_WIDTH), EXTRUSION_DEPTH + 2)
s3d.cut(outer, s3d.at(inner, z=-1))