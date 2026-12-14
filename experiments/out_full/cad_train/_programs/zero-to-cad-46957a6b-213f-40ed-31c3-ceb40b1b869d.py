import sand3d as s3d

OUTER_RADIUS = 40
BLOCK_LENGTH = 80
WALL_THICKNESS = 5
BORE_SMALL_DIA = 10
BORE_LARGE_DIA = 30
FILLET_RADIUS = 2
GROOVE_WIDTH = 12
GROOVE_DEPTH = 8
CHAMFER_DIST = 1

base = s3d.cylinder("base", OUTER_RADIUS * 2, BLOCK_LENGTH)
base = s3d.at(base, rx=90, y=-BLOCK_LENGTH / 2, z=OUTER_RADIUS)
s3d.hole(base, BORE_SMALL_DIA, depth=BLOCK_LENGTH + CHAMFER_DIST * 2, on=s3d.Frame((0, -BLOCK_LENGTH / 2, OUTER_RADIUS), normal=(0, 1, 0)))
cone_bore = s3d.cone("cone bore", BORE_LARGE_DIA, BLOCK_LENGTH, d2=BORE_SMALL_DIA)
cone_bore = s3d.at(cone_bore, rx=90, y=-BLOCK_LENGTH / 2, z=OUTER_RADIUS)
s3d.cut(base, cone_bore)
groove = s3d.box("groove cutter", GROOVE_DEPTH + CHAMFER_DIST, BLOCK_LENGTH + CHAMFER_DIST * 2, GROOVE_WIDTH + CHAMFER_DIST)
groove = s3d.at(groove, x=OUTER_RADIUS - GROOVE_DEPTH / 2, y=0, z=OUTER_RADIUS)
s3d.cut(base, groove)
s3d.chamfer(base, CHAMFER_DIST, angle=25)
