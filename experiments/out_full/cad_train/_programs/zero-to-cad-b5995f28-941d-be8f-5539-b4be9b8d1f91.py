import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 6.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 3.0
HOLE_DIAMETER = 11.0
HOLE_OFFSET = 20.0
CHAMFER_SIZE = 0.8

tray = s3d.extrude("tray", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
rib_outer = s3d.extrude("rib_outer", s3d.rect(PLATE_LENGTH + 2 * RIB_WIDTH, PLATE_WIDTH + 2 * RIB_WIDTH, chamfer=CHAMFER_SIZE), RIB_HEIGHT)
rib_inner = s3d.extrude("rib_inner", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), RIB_HEIGHT)
rib = s3d.cut(rib_outer, rib_inner)
rib = s3d.at(rib, z=PLATE_THICKNESS)
s3d.join(tray, rib)
s3d.hole(tray, HOLE_DIAMETER, on=[(HOLE_OFFSET, HOLE_OFFSET)], depth=PLATE_THICKNESS + RIB_HEIGHT - PLATE_THICKNESS / 4)