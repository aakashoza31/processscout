import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
BORDER_THICKNESS = 5.0
BORDER_HEIGHT = 8.0
HOLE_RADIUS = 2.0
HOLE_DEPTH = BASE_THICKNESS + BORDER_HEIGHT
CHAMFER_DISTANCE = 0.5
FILLET_RADIUS = 1.0

base = s3d.extrude("BasePlate", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
outer = s3d.extrude("RaisedBorder", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS), BORDER_HEIGHT, on=base.face("top"))
inner_length = BASE_LENGTH - 2 * BORDER_THICKNESS
inner_width = BASE_WIDTH - 2 * BORDER_THICKNESS
s3d.cut(outer, s3d.at(s3d.extrude("opening", s3d.rect(inner_length, inner_width, r=FILLET_RADIUS), BORDER_HEIGHT), z=BASE_THICKNESS))
s3d.join(base, outer)
s3d.hole(base, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.grid(2, 5, 40.0, 10.0).move(y=-20.0))