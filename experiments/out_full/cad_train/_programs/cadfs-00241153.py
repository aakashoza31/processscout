import sand3d as s3d

BASE_RADIUS = 3.125
BASE_THICKNESS = 1.5
PLATE_HALF_WIDTH = 2.5
PLATE_DEPTH = 3.0
PLATE_HEIGHT = 10.0
PLATE_CHAMFER = 1.8
NOTCH_WIDTH = 1.35
NOTCH_BOTTOM = 1.5
NOTCH_TOP = 3.1
GUSSET_WIDTH = 1.2
GUSSET_BOTTOM = 3.1
GUSSET_TOP = 5.1
GUSSET_THICKNESS = 1.5

base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_THICKNESS)
plate = s3d.extrude("upright plate", s3d.poly([
    (-PLATE_HALF_WIDTH, 0),
    (PLATE_HALF_WIDTH, 0),
    (PLATE_HALF_WIDTH, -PLATE_DEPTH + PLATE_CHAMFER),
    (PLATE_HALF_WIDTH - PLATE_CHAMFER, -PLATE_DEPTH),
    (-PLATE_HALF_WIDTH + PLATE_CHAMFER, -PLATE_DEPTH),
    (-PLATE_HALF_WIDTH, -PLATE_DEPTH + PLATE_CHAMFER),
]), PLATE_HEIGHT)
plate = s3d.at(plate, z=BASE_THICKNESS)
s3d.join(base, plate)
s3d.cut(base, s3d.at(s3d.extrude("notch", s3d.rect(PLATE_HALF_WIDTH * 2 + 2, NOTCH_WIDTH), NOTCH_TOP - NOTCH_BOTTOM), y=-NOTCH_WIDTH / 2, z=NOTCH_BOTTOM))
# The triangular lug is a prism along X; its profile is expressed in the Y-Z plane.
lug_profile = s3d.poly([(0, GUSSET_BOTTOM), (GUSSET_WIDTH, GUSSET_BOTTOM), (0, GUSSET_TOP)])
lug = s3d.extrude("gusset", lug_profile, GUSSET_THICKNESS)
lug = s3d.at(lug, z=0, rx=90, x=-GUSSET_THICKNESS / 2)
s3d.join(base, lug)