import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 40
BASE_HEIGHT = 10
HOLE_DIAMETER = 12
SLOT_WIDTH = 6
SLOT_HEIGHT = 20
SLOT_MARGIN = 4
FILLET_RADIUS = 3
CHAMFER = 1
SOCKET_DIAMETER = 14
SOCKET_DEPTH = 4
SOCKET_MARGIN = 2

base = s3d.extrude("RectangularSpacer", s3d.poly([(-40, -20), (37, -20), s3d.arc(center=(37, -17), r=3, start=-90, end=0), (40, 17), s3d.arc(center=(37, 17), r=3, start=0, end=90), (-40, 20)]), BASE_HEIGHT)
s3d.hole(base, HOLE_DIAMETER)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=BASE_HEIGHT, on=s3d.grid(2, 1, BASE_WIDTH - SLOT_WIDTH - 2 * SLOT_MARGIN, on=base.face("top")))
s3d.pocket(base, s3d.circle(SOCKET_DIAMETER), depth=SOCKET_DEPTH, on=base.face("top").move(y=-BASE_DEPTH / 2 + SOCKET_MARGIN))