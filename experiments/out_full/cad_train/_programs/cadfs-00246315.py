import sand3d as s3d

RADIUS = 6.0
CHAMFER_WIDTH = 1.0
LENGTH = 115.0
GROOVE_START = 8.0
GROOVE_END = 18.0
GROOVE_DEPTH = 1.0

part = s3d.revolve("part", [(0, 0), (RADIUS - CHAMFER_WIDTH, 0), (RADIUS, CHAMFER_WIDTH), (RADIUS, LENGTH - CHAMFER_WIDTH), (RADIUS - CHAMFER_WIDTH, LENGTH), (0, LENGTH)])
cutter = s3d.box("side_cut", GROOVE_DEPTH, 2 * RADIUS + 4, GROOVE_END - GROOVE_START)
cutter = s3d.at(cutter, x=RADIUS - GROOVE_DEPTH / 2, z=LENGTH - (GROOVE_START + GROOVE_END) / 2)
other = s3d.transform(s3d.copy(cutter), mirror="x")
s3d.cut(part, cutter, other)