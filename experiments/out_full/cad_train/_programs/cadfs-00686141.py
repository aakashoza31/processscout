import sand3d as s3d

DISK_RADIUS = 19.05
BASE_THICKNESS = 0.0254
CENTER_HOLE_RADIUS = 0.127
TAB_COUNT = 12
TAB_INNER_RADIUS = 15.86
TAB_OUTER_RADIUS = DISK_RADIUS
TAB_WIDTH = 0.635
TAB_HEIGHT = 0.254
CHAMFER_WIDTH = 0.254

part = s3d.cylinder("disk", 2 * DISK_RADIUS, BASE_THICKNESS)
tab_length = TAB_OUTER_RADIUS - TAB_INNER_RADIUS
tab_center_radius = (TAB_OUTER_RADIUS + TAB_INNER_RADIUS) / 2
tab = s3d.extrude("radial_tab", s3d.rect(tab_length, TAB_WIDTH), TAB_HEIGHT)
s3d.chamfer(tab, CHAMFER_WIDTH)
tabs = s3d.at(tab, on=s3d.ring(TAB_COUNT, tab_center_radius), x=0, z=BASE_THICKNESS)
s3d.join(part, tabs)
s3d.hole(part, 2 * CENTER_HOLE_RADIUS)
