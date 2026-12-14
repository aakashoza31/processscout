import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 20.0
DISK_THICKNESS = 10.0
BLADE_COUNT = 4
BLADE_HEIGHT = 12.0
BLADE_WIDTH = 8.0
TAB_COUNT = 4
TAB_WIDTH = 12.0
TAB_HEIGHT = 6.0
TAB_OVERLAP = 0.5
FILLET_RADIUS = 1.0
HOLE_DIAMETER = 4.0
HOLE_PATTERN_COUNT = 4
HUB_POCKET_DIAMETER = 6.0
HUB_POCKET_DEPTH = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
base = s3d.extrude("impeller", s3d.circle(OUTER_DIAMETER), DISK_THICKNESS)
s3d.hole(base, INNER_DIAMETER)
tabs = s3d.at(s3d.extrude("tab", s3d.rect(TAB_HEIGHT, TAB_WIDTH, r=FILLET_RADIUS), DISK_THICKNESS), on=s3d.ring(TAB_COUNT, outer_radius - TAB_OVERLAP + TAB_HEIGHT / 2))
s3d.join(base, tabs)
ribs = s3d.at(s3d.box("blade_rib", BLADE_HEIGHT, BLADE_WIDTH, DISK_THICKNESS), on=s3d.ring(BLADE_COUNT, inner_radius + BLADE_HEIGHT / 2))
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_PATTERN_COUNT, outer_radius))