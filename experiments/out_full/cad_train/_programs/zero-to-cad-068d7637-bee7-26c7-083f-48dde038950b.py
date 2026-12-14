import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 40.0
BASE_THICKNESS = 6.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 24.0
MOUNT_HOLE_DIA = 4.5
HOLE_EDGE_OFFSET = 10.0
TAP_HOLE_DIA = 3.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 4.0
RIB_OFFSET = 6.0
EDGE_FILLET = 2.0

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_HEIGHT, r=EDGE_FILLET), BASE_THICKNESS)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_LENGTH, r=EDGE_FILLET), depth=BASE_THICKNESS)
s3d.hole(base, MOUNT_HOLE_DIA, on=[(-BASE_WIDTH / 2 + HOLE_EDGE_OFFSET, 0), (BASE_WIDTH / 2 - HOLE_EDGE_OFFSET, 0)])
s3d.hole(base, TAP_HOLE_DIA, depth=BASE_HEIGHT, on=s3d.Frame((0, -BASE_HEIGHT / 2, BASE_THICKNESS / 2), normal=(0, -1, 0)))
ribs = s3d.at(s3d.box("Ribs", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=BASE_WIDTH / 2 - RIB_OFFSET, z=BASE_THICKNESS / 2 - RIB_THICKNESS / 2)
other_rib = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(base, ribs, other_rib)