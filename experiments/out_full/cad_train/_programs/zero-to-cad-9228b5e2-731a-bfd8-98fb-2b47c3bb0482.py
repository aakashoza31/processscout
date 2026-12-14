import sand3d as s3d

OUTER_DIA = 30.0
BASE_THICK = 5.0
RIDGE_WIDTH = 2.0
RIDGE_HEIGHT = 3.0
CENTRAL_BORE_DIA = 9.0
CHAMFER_DIST = 0.7
MOUNT_HOLE_DIA = 3.0
TAB_THICK = 2.0
TAB_WIDTH = 8.0
OVERLAP = 0.2
CUTTER_EXTRA_DEPTH = 2.0

def tab(x, y):
    return s3d.at(s3d.extrude("tab", s3d.rect(TAB_THICK, TAB_WIDTH), BASE_THICK), x=x, y=y)

base = s3d.extrude("base", s3d.circle(OUTER_DIA), BASE_THICK)
s3d.hole(base, CENTRAL_BORE_DIA)
ridge = s3d.extrude("ridge", s3d.circle(OUTER_DIA + 2 * RIDGE_WIDTH), RIDGE_HEIGHT)
s3d.chamfer(ridge, CHAMFER_DIST, edges="top")
ridge = s3d.at(ridge, z=BASE_THICK)
tab_radius = OUTER_DIA / 2 + TAB_THICK / 2 - OVERLAP
s3d.join(base, ridge, tab(tab_radius, 0), tab(0, tab_radius), tab(-tab_radius, 0), tab(0, -tab_radius))
s3d.hole(base, MOUNT_HOLE_DIA, on=[(tab_radius, 0), (0, tab_radius), (-tab_radius, 0), (0, -tab_radius)])
rib = s3d.extrude("rib", s3d.rect(OUTER_DIA / 2 * 0.6, 2.0), BASE_THICK * 0.2)
rib = s3d.at(rib, z=BASE_THICK * 0.4)
s3d.join(base, rib)