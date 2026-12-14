import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
HEIGHT = 20.0
RELIEF_DIAMETER = 45.0
RELIEF_DEPTH = 5.0
HOLE_DIAMETER = 8.0
HOLE_SPACING = 30.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.0

base = s3d.cylinder("Base", OUTER_DIAMETER, HEIGHT)
s3d.hole(base, INNER_DIAMETER)
s3d.pocket(base, s3d.circle(RELIEF_DIAMETER), depth=RELIEF_DEPTH, on=base.face("top"))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)
s3d.soften(base, FILLET_RADIUS / 3, angle=80)