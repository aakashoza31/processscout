import sand3d as s3d

LID_SIZE = 80.0
LID_THICKNESS = 6.0
RIM_FILLET = 5.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 4.0
HOLE_MARGIN = 12.0
HOLE_SPACING = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0

lid = s3d.extrude("lid", s3d.rect(LID_SIZE, LID_SIZE, r=RIM_FILLET), LID_THICKNESS)
horizontal_rib = s3d.extrude("horizontal rib", s3d.rect(LID_SIZE - 2 * RIM_FILLET, RIB_WIDTH, chamfer=CHAMFER_SIZE), RIB_HEIGHT)
s3d.at(horizontal_rib, z=LID_THICKNESS)
vertical_rib = s3d.extrude("vertical rib", s3d.rect(RIB_WIDTH, LID_SIZE - 2 * RIM_FILLET, chamfer=CHAMFER_SIZE), RIB_HEIGHT)
s3d.at(vertical_rib, z=LID_THICKNESS + RIB_HEIGHT)
s3d.join(lid, horizontal_rib, vertical_rib)
s3d.hole(lid, HOLE_DIAMETER, on=s3d.grid(5, 5, HOLE_SPACING, HOLE_SPACING))