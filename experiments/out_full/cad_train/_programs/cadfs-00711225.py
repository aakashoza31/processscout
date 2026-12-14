import sand3d as s3d

OUTER_RADIUS = 2.5
INNER_RADIUS = 0.5
THICKNESS = 1.0
TAB_HALF_WIDTH = 0.5
TAB_INNER_X = 1.5
TAB_OUTER_X = 3.5
FILLET_RADIUS = 0.5
CIRCLE_SEGMENTS = 96

part = s3d.extrude("AnnularPart", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(part, 2 * INNER_RADIUS)
tabs = s3d.at(s3d.extrude("Tab", s3d.rect(TAB_OUTER_X - TAB_INNER_X, 2 * TAB_HALF_WIDTH), THICKNESS), on=[s3d.Frame((-(TAB_INNER_X + TAB_OUTER_X) / 2, 0, 0)), s3d.Frame(((TAB_INNER_X + TAB_OUTER_X) / 2, 0, 0))])
s3d.join(part, tabs)
s3d.fillet(part, FILLET_RADIUS, edges="all")