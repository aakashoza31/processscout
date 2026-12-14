import sand3d as s3d

OUTER_RADIUS = 90.4875
INNER_RADIUS = 88.9
HEIGHT = 63.5
START_HEIGHT = 25.4
TAB_WIDTH = 6.35
TAB_DEPTH = 3.175
TAB_COUNT = 3
SEGMENTS = 192

band = s3d.extrude("Ring", s3d.circle(2 * OUTER_RADIUS), HEIGHT)
s3d.hole(band, 2 * INNER_RADIUS)
s3d.at(band, z=START_HEIGHT)
tabs = s3d.at(s3d.box("key", TAB_DEPTH, TAB_WIDTH, HEIGHT), on=s3d.ring(TAB_COUNT, INNER_RADIUS + TAB_DEPTH / 2, start=90), z=START_HEIGHT)
s3d.join(band, tabs)