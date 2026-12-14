import sand3d as s3d

WIDTH = 80.0
DEPTH = 30.0
BASE_HEIGHT = 10.0
SHAFT_RADIUS = 4.0
SHAFT_LENGTH = 30.0
HEAD_DIA = 12.0
HEAD_HEIGHT = 6.0
BLIND_HOLE_DIA = 5.0
BLIND_HOLE_DEPTH = 6.0
TAB_WIDTH = 8.0
TAB_HEIGHT = 12.0
TAB_THICKNESS = 3.0
CHAMFER = 0.8

base = s3d.extrude("Base", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), BASE_HEIGHT)
s3d.pocket(base, s3d.rect(WIDTH - 20.0, BASE_HEIGHT / 2), depth=DEPTH / 2 + 0.5, on=base.face("+Y").move(y=BASE_HEIGHT / 2))
s3d.hole(base, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=base.face("-Y").move(y=BASE_HEIGHT))

tab = s3d.at(s3d.box("MountingTab", TAB_HEIGHT, TAB_WIDTH, TAB_THICKNESS), x=WIDTH / 2 + TAB_HEIGHT / 2, z=(BASE_HEIGHT - TAB_THICKNESS) / 2)
s3d.join(base, [tab, s3d.transform(s3d.copy(tab), mirror="x")])
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH), z=BASE_HEIGHT)
head = s3d.at(s3d.extrude("HexHead", s3d.polygon(6, HEAD_DIA), HEAD_HEIGHT), z=BASE_HEIGHT + SHAFT_LENGTH)
s3d.join(base, shaft, head)