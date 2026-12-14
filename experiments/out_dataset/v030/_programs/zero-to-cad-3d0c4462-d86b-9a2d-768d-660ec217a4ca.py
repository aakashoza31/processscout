import sand3d as s3d

MAIN_LENGTH = 80
BRANCH_LENGTH = 40
OUTER_RADIUS = 10
INNER_RADIUS = 8
CHAMFER_DIST = 0.5
POCKET_WIDTH = 12
POCKET_LENGTH = 20
POCKET_DEPTH = 1.5
HOLE_DIAMETER = 4

profile = s3d.poly([(OUTER_RADIUS, 0), s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=0, end=180), (-INNER_RADIUS, 0), s3d.arc(center=(0, 0), r=INNER_RADIUS, start=180, end=0)])
tube = s3d.extrude("D profile tube", profile, MAIN_LENGTH)
tube = s3d.transform(tube, x=-MAIN_LENGTH / 2, ry=90, y=-OUTER_RADIUS / 2, z=OUTER_RADIUS)
s3d.chamfer(tube, CHAMFER_DIST, angle=30)
s3d.pocket(tube, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=s3d.bbox(tube, "+Y").move(x=0))
