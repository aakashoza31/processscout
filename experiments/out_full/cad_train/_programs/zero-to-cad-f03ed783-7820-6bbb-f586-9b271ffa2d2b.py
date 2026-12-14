import sand3d as s3d

LENGTH = 85
WIDTH = 30
THICKNESS = 2
TAB_LENGTH = 12
TAB_WIDTH = 8

plate = s3d.extrude("plate", s3d.poly([
    (-LENGTH/2, -WIDTH/2),
    (LENGTH/2, -WIDTH/2),
    (LENGTH/2, WIDTH/2),
    (-LENGTH/2 + TAB_LENGTH, WIDTH/2),
    (-LENGTH/2 + TAB_LENGTH, -WIDTH/2 + TAB_WIDTH),
    (-LENGTH/2, -WIDTH/2 + TAB_WIDTH),
    (-LENGTH/2, -WIDTH/2)
]), THICKNESS)
