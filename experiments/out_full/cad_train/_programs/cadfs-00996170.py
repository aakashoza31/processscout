import sand3d as s3d

OUTER_RADIUS = 88.9
OUTER_BAND_INNER_RADIUS = 85.725
MIDDLE_BAND_OUTER_RADIUS = 79.375
MIDDLE_BAND_INNER_RADIUS = 76.2
INNER_BAND_OUTER_RADIUS = 69.85
INNER_BAND_INNER_RADIUS = 66.675
BAR_WIDTH = 6.35
PART_HEIGHT = 6.35
INNER_END = 76.13
RING_END = 88.84

outer = s3d.extrude("outer_ring", s3d.circle(OUTER_RADIUS * 2), PART_HEIGHT)
s3d.hole(outer, OUTER_BAND_INNER_RADIUS * 2)
middle = s3d.extrude("middle_ring", s3d.circle(MIDDLE_BAND_OUTER_RADIUS * 2), PART_HEIGHT)
s3d.hole(middle, MIDDLE_BAND_INNER_RADIUS * 2)
inner = s3d.extrude("inner_ring", s3d.circle(INNER_BAND_OUTER_RADIUS * 2), PART_HEIGHT)
s3d.hole(inner, INNER_BAND_INNER_RADIUS * 2)
bars = s3d.extrude("cross_bars", s3d.rect(BAR_WIDTH, OUTER_RADIUS * 2), PART_HEIGHT)
bar2 = s3d.extrude("cross_bar", s3d.rect(OUTER_RADIUS * 2, BAR_WIDTH), PART_HEIGHT)
tabs = s3d.extrude("tabs", s3d.rect(RING_END - INNER_END, BAR_WIDTH), PART_HEIGHT)
tabs = s3d.at(tabs, x=(INNER_END + RING_END) / 2)
tab_negx = s3d.transform(s3d.copy(tabs), mirror="x")
tab_y = s3d.transform(s3d.copy(tabs), rz=90)
tab_negy = s3d.transform(s3d.copy(tab_y), mirror="y")
center = s3d.extrude("center_square", s3d.rect(BAR_WIDTH, BAR_WIDTH), PART_HEIGHT)
s3d.join(outer, middle, inner, bars, bar2, tabs, tab_negx, tab_y, tab_negy, center)