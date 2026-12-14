import sand3d as s3d

BEAM_LENGTH = 1828.8
BEAM_WIDTH = 38.1
BEAM_HEIGHT = 88.9
CORNER_RADIUS = 3.175
TAB_WIDTH = 38.1
TAB_HEIGHT = 95.25
TAB_DEPTH = 76.2
TAB_OFFSET = 25.4
TAB_CENTER = 76.2

beam_frame = s3d.Frame((0, TAB_DEPTH / 3, BEAM_HEIGHT / 2)).turn(ry=90)
beam = s3d.extrude("Beam", s3d.rect(BEAM_HEIGHT, BEAM_WIDTH, r=CORNER_RADIUS), BEAM_LENGTH, both=True, on=beam_frame)
tab = s3d.box("SideTab", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT)
tab = s3d.at(tab, x=TAB_CENTER, y=-BEAM_WIDTH / 2 + TAB_OFFSET - TAB_DEPTH / 2 + TAB_DEPTH / 3, z=0)
tab_other = s3d.transform(s3d.copy(tab), mirror="x")
s3d.join(beam, tab, tab_other)