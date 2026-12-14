import sand3d as s3d

BLOCK_THICKNESS = 15.0
OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 5.0
POCKET_HEIGHT = 10.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_ANGLE = 45.0

profile = s3d.poly([s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=0, end=180), s3d.arc(center=(0, 0), r=INNER_RADIUS, start=180, end=360)])
sector = s3d.extrude("Sector", profile, BLOCK_THICKNESS)
s3d.pocket(sector, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=s3d.Frame((0, INNER_RADIUS - POCKET_DEPTH / 2, BLOCK_THICKNESS)))
s3d.hole(sector, HOLE_DIAMETER, on=s3d.ring(2, OUTER_RADIUS - 5, start=HOLE_OFFSET_ANGLE, angle=180))