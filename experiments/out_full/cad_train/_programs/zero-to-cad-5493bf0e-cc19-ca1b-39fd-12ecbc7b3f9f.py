import sand3d as s3d

PLATE_WIDTH = 80
PLATE_HEIGHT = 80
PLATE_THICKNESS = 5
RIB_OFFSET = 3
RIB_EXTENSION = 2
HOLE_DIA = 4.5
HOLE_SPACING = 20
CHAMFER_SIZE = 0.5
HOLE_COUNT_X = 3
HOLE_COUNT_Y = 3

outer = s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CHAMFER_SIZE)
inner = s3d.rect(PLATE_WIDTH - 2 * RIB_OFFSET, PLATE_HEIGHT - 2 * RIB_OFFSET, chamfer=CHAMFER_SIZE)
base = s3d.extrude("result", outer, PLATE_THICKNESS)
rib = s3d.extrude("rib", outer, RIB_EXTENSION)
rib = s3d.cut(rib, s3d.extrude("rib_opening", inner, RIB_EXTENSION * 3))
rib = s3d.at(rib, z=PLATE_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIA, on=s3d.grid(HOLE_COUNT_X, HOLE_COUNT_Y, HOLE_SPACING, HOLE_SPACING))