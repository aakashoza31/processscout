import sand3d as s3d

FLANGE_SIZE = 80.0
FLANGE_THICKNESS = 8.0
CORNER_RADIUS = 5.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 6.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 90.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_LENGTH = POCKET_WIDTH + 10.0
HOLE_OFFSET = FLANGE_SIZE / 4

flange = s3d.extrude("Flange", s3d.rect(FLANGE_SIZE, FLANGE_SIZE, r=CORNER_RADIUS), FLANGE_THICKNESS)
pocket = s3d.box("Underside pocket", POCKET_WIDTH, POCKET_WIDTH, POCKET_DEPTH)
s3d.cut(flange, pocket)
rib_offset = RIB_LENGTH / 2 + POCKET_WIDTH / 2 + 2
rib_z = FLANGE_THICKNESS / 2 - RIB_THICKNESS / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), x=0, y=rib_offset, z=rib_z)
ribs = [rib, s3d.transform(s3d.copy(rib), mirror="y"), s3d.transform(s3d.copy(rib), mirror="x", rz=90), s3d.transform(s3d.copy(rib), mirror="x", rz=-90)]
s3d.join(flange, ribs)
s3d.hole(flange, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))