import sand3d as s3d
import math
FRAME_WIDTH = 80.0
FRAME_HEIGHT = 60.0
FRAME_THICKNESS = 5.0
WALL_THICKNESS = 6.0
CORE_MARGIN = 5.0
HEX_SIDE = 3.0
CHAMFER_DISTANCE = 0.5
TAB_WIDTH = 12.0
TAB_HEIGHT = 6.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 8.0
INNER_WIDTH = FRAME_WIDTH - 2 * WALL_THICKNESS - 2 * CORE_MARGIN
INNER_HEIGHT = FRAME_HEIGHT - 2 * WALL_THICKNESS - 2 * CORE_MARGIN
ROW_SPACING = 1.5 * HEX_SIDE
COL_SPACING = math.sqrt(3) * HEX_SIDE
CUTTER_EXTRA_DEPTH = 1.0
base = s3d.box("Frame", FRAME_WIDTH, FRAME_HEIGHT, FRAME_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE)
cell_tool = s3d.extrude("Hex cutter", s3d.polygon(6, HEX_SIDE), FRAME_THICKNESS + CUTTER_EXTRA_DEPTH)
cells = s3d.at(cell_tool, on=s3d.grid(12, 9, COL_SPACING, ROW_SPACING, stagger=True), z=-CUTTER_EXTRA_DEPTH / 2)
s3d.cut(base, cells)

def side_tab(cx, hx):
    piece = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, FRAME_THICKNESS), x=cx)
    s3d.hole(piece, HOLE_DIAMETER, on=(cx + hx, 0))
    return piece
left_tab = side_tab(-FRAME_WIDTH / 2 - TAB_WIDTH / 2, -TAB_WIDTH / 2 + HOLE_OFFSET)
right_tab = side_tab(FRAME_WIDTH / 2 + TAB_WIDTH / 2, TAB_WIDTH / 2 - HOLE_OFFSET)
bottom_tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, FRAME_THICKNESS), y=-FRAME_HEIGHT / 2 - TAB_HEIGHT / 2)
top_tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, FRAME_THICKNESS), y=FRAME_HEIGHT / 2 + TAB_HEIGHT / 2)
s3d.join(base, left_tab, right_tab, bottom_tab, top_tab)