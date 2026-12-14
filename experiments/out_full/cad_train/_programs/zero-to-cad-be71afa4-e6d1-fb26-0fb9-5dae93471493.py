import sand3d as s3d

TOTAL_WIDTH = 60.0
TOTAL_DEPTH = 40.0
BASE_THICKNESS = 8.0
TAB_WIDTH = 20.0
CAVITY_RADIUS = 10.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_SPACING = 30.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 3.0
RIB_SPACING = 15.0
RIB_LENGTH = 30.0

outline = [(-TOTAL_WIDTH / 2, -TOTAL_DEPTH / 2), (TOTAL_WIDTH / 2, -TOTAL_DEPTH / 2), (TOTAL_WIDTH / 2 + TAB_WIDTH, 0), (TOTAL_WIDTH / 2, TOTAL_DEPTH / 2), (-TOTAL_WIDTH / 2, TOTAL_DEPTH / 2)]
part = s3d.extrude("Part", s3d.poly(outline, fillet=FILLET_RADIUS), BASE_THICKNESS)
s3d.hole(part, CAVITY_RADIUS * 2)
s3d.hole(part, MOUNTING_HOLE_DIA, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING))
rib_count = int(TOTAL_DEPTH / RIB_SPACING)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_LENGTH, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING), z=-RIB_HEIGHT)
s3d.chamfer(part, CHAMFER_DIST, edges="bottom")
s3d.join(part, ribs)
s3d.chamfer(part, CHAMFER_DIST, edges="bottom")