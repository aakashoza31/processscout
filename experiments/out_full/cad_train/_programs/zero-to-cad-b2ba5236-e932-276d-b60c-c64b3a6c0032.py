import sand3d as s3d

OUTER_RADIUS = 40.0
THICKNESS = 15.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 8.0
RIB_COUNT = 6
RIB_OVERLAP = 0.5
CENTRAL_HOLE_DIA = 12.0
MOUNTING_HOLE_DIA = 6.0
MOUNTING_HOLE_OFFSET = 30.0
FILLET_RADIUS = 1.0
POCKET_DEPTH = 3.0
POCKET_WIDTH = 20.0
POCKET_LENGTH = 30.0

plate = s3d.at(s3d.cylinder("Part", OUTER_RADIUS * 2, THICKNESS), z=THICKNESS / 2)
rib = s3d.extrude("rib", s3d.rect(RIB_HEIGHT, RIB_WIDTH, r=FILLET_RADIUS), THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_RADIUS - RIB_OVERLAP + RIB_HEIGHT / 2, start=90))
part = s3d.join(plate, ribs)
s3d.hole(part, CENTRAL_HOLE_DIA)
s3d.hole(part, MOUNTING_HOLE_DIA, on=[(-MOUNTING_HOLE_OFFSET, 0), (MOUNTING_HOLE_OFFSET, 0)])
pocket_cutter = s3d.at(s3d.box("pocket cutter", POCKET_WIDTH, POCKET_LENGTH, THICKNESS * 0.7), z=THICKNESS * 0.25)
part = s3d.cut(part, pocket_cutter)