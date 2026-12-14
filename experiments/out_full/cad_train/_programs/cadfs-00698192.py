import sand3d as s3d
OUTER_WIDTH = 820.0
OUTER_LENGTH = 1563.89
BORDER_WIDTH = 19.05
BASE_DEPTH = 254.0
RIM_HEIGHT = 19.05
base = s3d.box("base", OUTER_WIDTH, OUTER_LENGTH, BASE_DEPTH)
inner_cut = s3d.box("inner_cut", OUTER_WIDTH - 2 * BORDER_WIDTH, OUTER_LENGTH - 2 * BORDER_WIDTH, RIM_HEIGHT)
inner_cut = s3d.at(inner_cut, z=BASE_DEPTH)
rim_block = s3d.box("rim_block", OUTER_WIDTH, OUTER_LENGTH, RIM_HEIGHT)
rim_block = s3d.at(rim_block, z=BASE_DEPTH)
rim = s3d.cut(rim_block, inner_cut)
tray = s3d.join(base, rim)