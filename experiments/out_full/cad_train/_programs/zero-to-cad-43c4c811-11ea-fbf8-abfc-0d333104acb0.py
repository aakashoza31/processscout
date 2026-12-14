import sand3d as s3d

BASE_WIDTH = 80.0
TOP_DIAMETER = 30.0
TOTAL_HEIGHT = 80.0
LOFT_STEPS = 5
HOLE_DIAMETER = 5.0
HOLE_SPACING = 10.0
CHAMFER_DISTANCE = 2.0

body = s3d.extrude("body", s3d.rect(BASE_WIDTH, BASE_WIDTH), 64, taper=17.35)
crown = s3d.loft("crown", s3d.at(s3d.rect(40, 40), z=64), s3d.at(s3d.circle(TOP_DIAMETER), z=TOTAL_HEIGHT))
part = s3d.join(body, crown)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))