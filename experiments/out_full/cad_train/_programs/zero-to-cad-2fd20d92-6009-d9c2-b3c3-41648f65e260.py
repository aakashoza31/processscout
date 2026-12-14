import sand3d as s3d

OUTER_DIA = 80
BLOCK_HEIGHT = 30
WALL_THICKNESS = 5
BORE_DIA = 20
RIB_THICKNESS = 4
RIB_WIDTH = 8
HOLE_DIA = 6
HOLE_DEPTH = BLOCK_HEIGHT / 2
CHAMFER_SIZE = 1

outer = s3d.cylinder("parametric_part", OUTER_DIA, BLOCK_HEIGHT)
s3d.cut(outer, s3d.at(s3d.cylinder("cavity", OUTER_DIA - 2 * WALL_THICKNESS, BLOCK_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
s3d.hole(outer, BORE_DIA)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, BLOCK_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(4, OUTER_DIA / 2 - WALL_THICKNESS - RIB_THICKNESS / 2))
s3d.join(outer, ribs)
s3d.hole(outer, HOLE_DIA, depth=HOLE_DEPTH + WALL_THICKNESS, on=s3d.ring(6, (OUTER_DIA / 2 - WALL_THICKNESS) / 2).move(z=BLOCK_HEIGHT))