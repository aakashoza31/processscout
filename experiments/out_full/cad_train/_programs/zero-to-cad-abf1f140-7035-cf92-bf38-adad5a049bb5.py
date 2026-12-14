import sand3d as s3d

RAIL_LENGTH = 80.0
RAIL_RADIUS = 20.0
SET_SCREW_HOLE_DIAMETER = 4.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 6.0
CHAMFER_SIZE = 1.0

rail = s3d.extrude("D-shaped guide rail", s3d.poly([(0, -RAIL_RADIUS), s3d.arc(center=(0, 0), r=RAIL_RADIUS, start=-90, end=90), (0, RAIL_RADIUS)]), RAIL_LENGTH)
s3d.hole(rail, SET_SCREW_HOLE_DIAMETER, on=s3d.Frame((RAIL_RADIUS, 0, RAIL_LENGTH / 2), normal=(1, 0, 0)), depth=RAIL_RADIUS * 2 + CHAMFER_SIZE, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.chamfer(rail, CHAMFER_SIZE, angle=30)