import sand3d as s3d

BASE_LENGTH = 30.0
BASE_WIDTH = 20.0
BASE_HEIGHT = 1.25
UPPER_LENGTH = 28.0
UPPER_WIDTH = 18.0
UPPER_HEIGHT = 2.6
OPENING_LENGTH = 26.0
OPENING_WIDTH = 16.0
CORNER_CUT = 3.0
BASE_EDGE_BEVEL = 0.55
TOTAL_HEIGHT = BASE_HEIGHT + UPPER_HEIGHT

base = s3d.extrude("tray base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CORNER_CUT), BASE_HEIGHT)
s3d.chamfer(base, BASE_EDGE_BEVEL, edges="bottom")
outer = s3d.extrude("tray wall outer", s3d.rect(UPPER_LENGTH, UPPER_WIDTH, chamfer=CORNER_CUT), UPPER_HEIGHT)
inner = s3d.extrude("tray wall opening", s3d.rect(OPENING_LENGTH, OPENING_WIDTH, chamfer=CORNER_CUT), UPPER_HEIGHT)
s3d.cut(outer, inner)
s3d.at(outer, z=BASE_HEIGHT)
s3d.join(base, outer)