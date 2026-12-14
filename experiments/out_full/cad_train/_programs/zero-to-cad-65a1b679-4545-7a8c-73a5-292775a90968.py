import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
OUTER_CHAMFER = 2.0
CLIP_WIDTH = 30.0
CLIP_DEPTH = 20.0
CLIP_HEIGHT = 10.0
CLIP_WALL = 2.0
CLIP_GAP = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 25.0
HOLE_OFFSET = 15.0
RIB_WIDTH = 10.0

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, chamfer=OUTER_CHAMFER), PANEL_THICKNESS)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(2, 2, PANEL_WIDTH - 2 * HOLE_SPACING, PANEL_HEIGHT - 2 * HOLE_OFFSET))
clip_center_y = -PANEL_HEIGHT / 2 + CLIP_DEPTH / 2 + 5.0
outer = s3d.box("Clip outer", CLIP_WIDTH, CLIP_DEPTH, CLIP_HEIGHT)
inner = s3d.box("Clip inner", CLIP_WIDTH - 2 * CLIP_WALL, CLIP_DEPTH - 2 * CLIP_WALL, CLIP_HEIGHT + 1)
inner = s3d.at(inner, z=-0.5)
s3d.cut(outer, inner)
gap = s3d.box("Clip gap", CLIP_GAP, CLIP_DEPTH, CLIP_HEIGHT + 1)
gap = s3d.at(gap, y=CLIP_DEPTH / 2 - CLIP_GAP / 2, z=-0.5)
s3d.cut(outer, gap)
outer = s3d.at(outer, y=clip_center_y)
s3d.cut(panel, outer)