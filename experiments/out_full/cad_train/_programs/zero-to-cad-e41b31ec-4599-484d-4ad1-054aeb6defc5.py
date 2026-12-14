import sand3d as s3d
import math

FLANGE_SIZE = 80.0
FLANGE_THICKNESS = 10.0
CORNER_RADIUS = 10.0
HOLE_DIAMETER = 20.0
POCKET_DEPTH = 8.0
CHAMFER_SIZE = 1.0
INSERT_DIAMETER = 12.0
INSERT_LENGTH = 12.0

HALF_SIZE = FLANGE_SIZE / 2
ARC_RADIUS = CORNER_RADIUS / math.sqrt(2)
outline = s3d.poly([
    (-HALF_SIZE + CORNER_RADIUS, -HALF_SIZE),
    (HALF_SIZE - CORNER_RADIUS, -HALF_SIZE),
    s3d.arc(center=(HALF_SIZE - CORNER_RADIUS / 2, -HALF_SIZE + CORNER_RADIUS / 2), r=ARC_RADIUS, start=225, end=405),
    (HALF_SIZE, HALF_SIZE - CORNER_RADIUS),
    s3d.arc(center=(HALF_SIZE - CORNER_RADIUS / 2, HALF_SIZE - CORNER_RADIUS / 2), r=ARC_RADIUS, start=315, end=495),
    (-HALF_SIZE + CORNER_RADIUS, HALF_SIZE),
    s3d.arc(center=(-HALF_SIZE + CORNER_RADIUS / 2, HALF_SIZE - CORNER_RADIUS / 2), r=ARC_RADIUS, start=45, end=225),
    (-HALF_SIZE, -HALF_SIZE + CORNER_RADIUS),
    s3d.arc(center=(-HALF_SIZE + CORNER_RADIUS / 2, -HALF_SIZE + CORNER_RADIUS / 2), r=ARC_RADIUS, start=135, end=315),
])
base = s3d.at(s3d.extrude("Flange", outline, FLANGE_THICKNESS), z=2)
s3d.pocket(base, s3d.circle(HOLE_DIAMETER), depth=POCKET_DEPTH, on=base.face("top"))
s3d.chamfer(base, CHAMFER_SIZE)
insert = s3d.at(s3d.cylinder("Insert", INSERT_DIAMETER, INSERT_LENGTH), z=0)
s3d.join(base, insert)