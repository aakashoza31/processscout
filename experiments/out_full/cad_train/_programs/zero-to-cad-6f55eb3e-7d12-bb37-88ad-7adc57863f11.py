import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_THICKNESS = 12.0
CENTRAL_HOLE_D = 15.0
CORNER_OFFSET = 12.0
THREAD_HOLE_D = 6.0
COUNTERBORE_R = 8.0
COUNTERBORE_DEPTH = 4.0
FILLET_RADIUS = 1.0
CHAMFER_SIZE = 0.5
TAB_LENGTH = 20.0
TAB_WIDTH = 15.0

plate = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=FILLET_RADIUS), BLOCK_THICKNESS)
s3d.at(plate, z=-BLOCK_THICKNESS / 2)
tab = s3d.extrude("tab", s3d.rect(TAB_LENGTH, TAB_WIDTH), BLOCK_THICKNESS - CHAMFER_SIZE)
s3d.at(tab, y=BLOCK_WIDTH / 2 + TAB_WIDTH / 2, z=0)
top_cap = s3d.extrude("tab cap", s3d.rect(TAB_LENGTH - 2 * CHAMFER_SIZE, TAB_WIDTH - 2 * CHAMFER_SIZE), CHAMFER_SIZE)
s3d.at(top_cap, y=BLOCK_WIDTH / 2 + TAB_WIDTH / 2, z=BLOCK_THICKNESS - CHAMFER_SIZE)
s3d.join(plate, tab, top_cap)
s3d.hole(plate, CENTRAL_HOLE_D)
corner_frames = s3d.grid(2, 2, BLOCK_LENGTH - 2 * CORNER_OFFSET, BLOCK_WIDTH - 2 * CORNER_OFFSET)
s3d.hole(plate, COUNTERBORE_R, on=corner_frames)
s3d.hole(plate, COUNTERBORE_R + 2, depth=COUNTERBORE_DEPTH, on=corner_frames)
