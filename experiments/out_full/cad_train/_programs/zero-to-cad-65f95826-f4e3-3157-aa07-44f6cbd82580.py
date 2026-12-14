import sand3d as s3d

WIDTH = 60.0
HEIGHT = 30.0
THICKNESS = 8.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 15.0
POCKET_DEPTH = 4.0
SIDE_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 40.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 12.0
RIB_OFFSET = 5.0

base = s3d.extrude("Base", s3d.rect(WIDTH, HEIGHT, r=SIDE_FILLET_RADIUS), THICKNESS)
pocket = s3d.extrude("Pocket cutter", s3d.rect(POCKET_WIDTH, POCKET_HEIGHT, r=SIDE_FILLET_RADIUS), THICKNESS)
pocket = s3d.at(pocket, z=THICKNESS - POCKET_DEPTH)
s3d.cut(base, pocket)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT, r=SIDE_FILLET_RADIUS), THICKNESS / 2)
rib = s3d.at(rib, x=-0.5 * (WIDTH - RIB_WIDTH), z=THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, WIDTH - HOLE_SPACING))