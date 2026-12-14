import sand3d as s3d

ROD_LENGTH = 80.0
ROD_WIDTH = 20.0
ROD_THICKNESS = 10.0
EDGE_RADIUS = 2.0
HEPTAGON_RADIUS = 3.0
LONGITUDINAL_SPACING = 12.0
ROW_SPACING = 16.0
NUM_ROWS = 4
NUM_COLS = 5
POCKET_WIDTH = 10.0
POCKET_HEIGHT = 6.0
POCKET_DEPTH = 8.0

CENTRAL_LENGTH = ROD_LENGTH - ROD_WIDTH
END_OFFSET = CENTRAL_LENGTH / 2
body = s3d.extrude("central_section", s3d.rect(CENTRAL_LENGTH, ROD_WIDTH, chamfer=EDGE_RADIUS), ROD_THICKNESS)
ends = s3d.at(s3d.cylinder("end", ROD_WIDTH, ROD_THICKNESS), on=[s3d.Frame((-END_OFFSET, 0, ROD_THICKNESS / 2)), s3d.Frame((END_OFFSET, 0, ROD_THICKNESS / 2))])
s3d.join(body, ends)
cutter = s3d.extrude("heptagon_cutter", s3d.polygon(7, HEPTAGON_RADIUS * 2), ROD_THICKNESS * 3)
s3d.cut(body, s3d.at(cutter, x=-4, y=0, z=-ROD_THICKNESS))