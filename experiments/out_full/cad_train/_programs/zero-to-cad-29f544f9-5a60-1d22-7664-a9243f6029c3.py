import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
BORDER_HEIGHT = 8.0
OUTER_MAJOR = 70.0
OUTER_MINOR = 50.0
INNER_MAJOR = 60.0
INNER_MINOR = 40.0
CHAMFER_SIZE = 1.0
BOLT_HOLE_DIA = 5.0
BOLT_OFFSET_X = 30.0
BOLT_OFFSET_Y = 20.0

plate = s3d.extrude("plate", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
outer = s3d.ellipse(OUTER_MAJOR, OUTER_MINOR)
inner = s3d.ellipse(INNER_MAJOR, INNER_MINOR)
rim_profile = s3d.offset(outer, 0) if False else None
rim = s3d.extrude("rim", outer, BORDER_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS)))
opening = s3d.extrude("opening", inner, BORDER_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS)))
s3d.cut(rim, opening)
s3d.join(plate, rim)
s3d.hole(plate, BOLT_HOLE_DIA, on=[(BOLT_OFFSET_X, BOLT_OFFSET_Y), (BOLT_OFFSET_X, -BOLT_OFFSET_Y), (-BOLT_OFFSET_X, BOLT_OFFSET_Y), (-BOLT_OFFSET_X, -BOLT_OFFSET_Y)])