import sand3d as s3d

BAR_WIDTH = 10.0
BAR_LENGTH = 45.43 - (-22.31)
BAR_DEPTH = 5.0
HOLE_RADIUS = 1.5
CHAMFER_END_OFFSET = 5.0
CHAMFER_SIDE_OFFSET = 1.0
BAR_CENTER_Y = (45.43 + -22.31) / 2

bar = s3d.extrude("bar", s3d.poly([(-BAR_WIDTH / 2, -BAR_LENGTH / 2), (BAR_WIDTH / 2, -BAR_LENGTH / 2), (BAR_WIDTH / 2, BAR_LENGTH / 2 - CHAMFER_END_OFFSET), (BAR_WIDTH / 2 - CHAMFER_SIDE_OFFSET, BAR_LENGTH / 2), (-BAR_WIDTH / 2 + CHAMFER_SIDE_OFFSET, BAR_LENGTH / 2), (-BAR_WIDTH / 2, BAR_LENGTH / 2 - CHAMFER_END_OFFSET)]), BAR_DEPTH)
# Through-hole centres measured along the bar from its midpoint; X stays on the centreline.
HOLE_CENTRES = [(0, -18.91 - BAR_CENTER_Y), (0, 14.44 - BAR_CENTER_Y)]
s3d.hole(bar, HOLE_RADIUS * 2, on=HOLE_CENTRES)