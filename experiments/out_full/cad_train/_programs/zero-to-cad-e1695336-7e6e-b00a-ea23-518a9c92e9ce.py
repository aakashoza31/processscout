import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 8.0
TOP_LENGTH = 60.0
TOP_WIDTH = 30.0
TOP_OFFSET = 30.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 4.0

base = s3d.at(s3d.box("BasePlate", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS), z=3)
loft = s3d.loft("Loft",
    s3d.at(s3d.rect(BASE_LENGTH - 10, BASE_WIDTH - 10), z=11),
    s3d.at(s3d.rect(TOP_LENGTH, TOP_WIDTH), z=11 + TOP_OFFSET))
rib = s3d.box("Rib", BASE_THICKNESS + TOP_OFFSET, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, x=-BASE_LENGTH / 2 + RIB_THICKNESS / 2 + (BASE_THICKNESS + TOP_OFFSET) / 2)
s3d.join(base, loft, rib)