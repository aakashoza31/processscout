import sand3d as s3d

FRAME_WIDTH = 80.0
FRAME_HEIGHT = 60.0
FRAME_THICKNESS = 5.0
OUTER_CORNER_RADIUS = 4.0
GUSSET_SIZE = 12.0
CLIP_TAB_WIDTH = 30.0
CLIP_TAB_DEPTH = 6.0
CLIP_CHAMFER = 0.8

inner_width = FRAME_WIDTH - 2 * FRAME_THICKNESS
inner_height = FRAME_HEIGHT - 2 * FRAME_THICKNESS
Y_SHIFT = CLIP_TAB_DEPTH / 2
frame = s3d.extrude("frame", s3d.rect(FRAME_WIDTH, FRAME_HEIGHT, r=OUTER_CORNER_RADIUS), FRAME_THICKNESS)
s3d.at(frame, y=Y_SHIFT)
opening = s3d.extrude("opening", s3d.rect(inner_width, inner_height, r=OUTER_CORNER_RADIUS), FRAME_THICKNESS + 2)
s3d.at(opening, y=Y_SHIFT, z=-1)
frame = s3d.cut(frame, opening)

for x, y, sx, sy in [(inner_width / 2, inner_height / 2, 1, 1), (-inner_width / 2, inner_height / 2, -1, 1), (-inner_width / 2, -inner_height / 2, -1, -1), (inner_width / 2, -inner_height / 2, 1, -1)]:
    brace = s3d.extrude("gusset", s3d.poly([(x, y), (x - sx * GUSSET_SIZE, y), (x, y - sy * GUSSET_SIZE)]), FRAME_THICKNESS)
    brace = s3d.at(brace, y=Y_SHIFT)
    frame = s3d.join(frame, brace)

tab_y = -FRAME_HEIGHT / 2 - CLIP_TAB_DEPTH / 2 + Y_SHIFT
half_tab_width = CLIP_TAB_WIDTH / 2
half_tab_depth = CLIP_TAB_DEPTH / 2
tab = s3d.extrude("clip tab", s3d.poly([(-half_tab_width + CLIP_CHAMFER, tab_y - half_tab_depth), (half_tab_width - CLIP_CHAMFER, tab_y - half_tab_depth), (half_tab_width, tab_y - half_tab_depth + CLIP_CHAMFER), (half_tab_width, tab_y + half_tab_depth - CLIP_CHAMFER), (half_tab_width - CLIP_CHAMFER, tab_y + half_tab_depth), (-half_tab_width + CLIP_CHAMFER, tab_y + half_tab_depth), (-half_tab_width, tab_y + half_tab_depth - CLIP_CHAMFER), (-half_tab_width, tab_y - half_tab_depth + CLIP_CHAMFER)]), FRAME_THICKNESS)
frame = s3d.join(frame, tab)