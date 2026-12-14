import sand3d as s3d

TAB_LENGTH = 70.0
TAB_WIDTH = 30.0
TAB_THICKNESS = 8.0
NOTCH_DEPTH = 6.0
NOTCH_WIDTH = 12.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_FROM_END = 20.0
TOP_RADIUS = 1.0
CHAMFER_DIST = 0.5
RIB_HEIGHT = 4.0
RIB_WIDTH = 40.0
RIB_THICKNESS = 8.0

base = s3d.extrude("Tab", s3d.rect(TAB_LENGTH, TAB_WIDTH), TAB_THICKNESS)
notch = s3d.at(s3d.box("Notch cutter", NOTCH_DEPTH + TAB_THICKNESS, NOTCH_WIDTH, TAB_THICKNESS + TAB_THICKNESS), x=-TAB_LENGTH / 2 - TAB_THICKNESS / 2 + NOTCH_DEPTH / 2, z=-TAB_THICKNESS / 2)
s3d.cut(base, notch)
s3d.hole(base, HOLE_DIAMETER, on=(TAB_LENGTH / 2 - HOLE_OFFSET_FROM_END, 0))
overlap = TOP_RADIUS / 1000
rib = s3d.at(s3d.box("Reinforcement rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT + overlap), z=TAB_THICKNESS - overlap)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_DIST, angle=75)
s3d.soften(base, TOP_RADIUS, angle=30)