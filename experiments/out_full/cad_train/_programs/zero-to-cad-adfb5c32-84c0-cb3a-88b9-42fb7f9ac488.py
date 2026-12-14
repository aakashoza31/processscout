import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CAVITY_WIDTH = 30.0
CAVITY_HEIGHT = 20.0
CHAMFER_SIZE = 0.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0

part = s3d.extrude("BasePlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
cavity = s3d.extrude("CavityCutter", s3d.rect(CAVITY_WIDTH, CAVITY_HEIGHT, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
part = s3d.cut(part, cavity)
rib = s3d.box("Rib", RIB_THICKNESS, PLATE_WIDTH - 2 * CHAMFER_SIZE, RIB_HEIGHT)
rib = s3d.at(rib, z=PLATE_THICKNESS - RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(5, 1, RIB_SPACING).move(x=-5))
part = s3d.join(part, ribs)
