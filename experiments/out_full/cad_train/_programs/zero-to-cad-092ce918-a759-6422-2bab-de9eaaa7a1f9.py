import sand3d as s3d

HALF_W = 40
HALF_D = 30
TAB_W = 20
TAB_D = 10
THICKNESS = 6

outline = s3d.poly([(-HALF_W, -HALF_D), (-HALF_W, -HALF_D + TAB_D / 2), (-HALF_W - TAB_W, -HALF_D + TAB_D / 2), (-HALF_W - TAB_W, -HALF_D + TAB_D), (-HALF_W, -HALF_D + TAB_D), (-HALF_W, HALF_D), (HALF_W, HALF_D), (HALF_W, -HALF_D + TAB_D), (HALF_W + TAB_W, -HALF_D + TAB_D), (HALF_W + TAB_W, -HALF_D + TAB_D / 2), (HALF_W, -HALF_D + TAB_D / 2), (HALF_W, -HALF_D)])
plate = s3d.extrude("ExtrudedOutline", outline, THICKNESS)