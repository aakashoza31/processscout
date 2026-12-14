import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
CENTRAL_HOLE_DIA = 10.0
MOUNTING_HOLE_DIA = 5.0
MOUNTING_HOLE_OFFSET = 12.0
CHAMFER_SIZE = 0.8

part = s3d.extrude("BasePlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
perimeter = s3d.extrude("PerimeterRib", s3d.rect(PLATE_LENGTH, RIB_WIDTH), RIB_HEIGHT)
perimeter = s3d.at(perimeter, y=PLATE_WIDTH / 2 - RIB_WIDTH / 2, z=PLATE_THICKNESS)
perimeter_pair = s3d.transform(s3d.copy(perimeter), mirror="y")
side = s3d.extrude("SideRib", s3d.rect(RIB_WIDTH, PLATE_WIDTH - 2 * RIB_WIDTH), RIB_HEIGHT)
side = s3d.at(side, x=PLATE_LENGTH / 2 - RIB_WIDTH / 2, z=PLATE_THICKNESS)
side_pair = s3d.transform(s3d.copy(side), mirror="x")
cross_x = s3d.extrude("CrossRibX", s3d.rect(PLATE_LENGTH, RIB_WIDTH), RIB_HEIGHT)
cross_x = s3d.at(cross_x, z=PLATE_THICKNESS)
cross_y = s3d.extrude("CrossRibY", s3d.rect(RIB_WIDTH, PLATE_WIDTH), RIB_HEIGHT)
cross_y = s3d.at(cross_y, z=PLATE_THICKNESS)
s3d.join(part, perimeter, perimeter_pair, side, side_pair, cross_x, cross_y)
s3d.hole(part, CENTRAL_HOLE_DIA)
s3d.hole(part, MOUNTING_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNTING_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNTING_HOLE_OFFSET))