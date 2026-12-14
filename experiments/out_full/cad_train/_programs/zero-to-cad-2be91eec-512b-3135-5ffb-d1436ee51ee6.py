import sand3d as s3d

BLOCK_WIDTH = 60.0
BLOCK_LENGTH = 40.0
BLOCK_HEIGHT = 20.0
WALL_THICKNESS = 3.0
TAB_WIDTH = 30.0
TAB_LENGTH = 20.0
BEARING_DIAMETER = 15.0
BEARING_DEPTH = 12.0
CHAMFER_SIZE = 0.8
MOUNTING_HOLE_DIA = 5.0
MOUNTING_HOLE_SPACING = 30.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_SPACING = 10.0

outer = s3d.extrude("outer", s3d.rect(BLOCK_WIDTH, BLOCK_LENGTH, chamfer=CHAMFER_SIZE), BLOCK_HEIGHT)
inner = s3d.extrude("inner cutter", s3d.rect(BLOCK_WIDTH - 2 * WALL_THICKNESS, BLOCK_LENGTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_SIZE), BLOCK_HEIGHT)
s3d.cut(outer, s3d.at(inner, z=WALL_THICKNESS))
tab = s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_LENGTH, chamfer=CHAMFER_SIZE), BLOCK_HEIGHT)
s3d.join(outer, s3d.at(tab, y=(BLOCK_LENGTH + TAB_LENGTH) / 2))
s3d.hole(outer, BEARING_DIAMETER, depth=BEARING_DEPTH, on=s3d.Frame((0, 0, BLOCK_HEIGHT)))
hole_frames = s3d.grid(2, 1, MOUNTING_HOLE_SPACING).move(y=BLOCK_LENGTH / 2 + TAB_LENGTH / 4).move(z=BLOCK_HEIGHT)
s3d.hole(outer, MOUNTING_HOLE_DIA, on=hole_frames)
rib_count = int((BLOCK_WIDTH - 2 * WALL_THICKNESS) // RIB_SPACING)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, BLOCK_LENGTH - 2 * WALL_THICKNESS), RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=-(BLOCK_WIDTH / 2) + WALL_THICKNESS + RIB_SPACING / 2 + RIB_SPACING * (rib_count - 1) / 2), z=WALL_THICKNESS)
s3d.join(outer, ribs)