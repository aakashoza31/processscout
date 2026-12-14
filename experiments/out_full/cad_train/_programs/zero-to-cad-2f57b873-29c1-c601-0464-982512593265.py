import sand3d as s3d
OVERALL_ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
THICKNESS = 12.0
CENTRAL_HOLE_D = 12.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 4.0
RIB_SPACING = 10.0
RIB_COUNT_PER_ARM = 3
DRILLING_HOLE_D = 6.0
DRILLING_RADIUS = 30.0
CHAMFER_SIZE = 0.5
OVERLAP = 0.5

base = s3d.at(s3d.extrude("CrossBase", s3d.poly([(-ARM_WIDTH/2, -OVERALL_ARM_LENGTH/2), (ARM_WIDTH/2, -OVERALL_ARM_LENGTH/2), (ARM_WIDTH/2, -ARM_WIDTH/2), (OVERALL_ARM_LENGTH/2, -ARM_WIDTH/2), (OVERALL_ARM_LENGTH/2, ARM_WIDTH/2), (ARM_WIDTH/2, ARM_WIDTH/2), (ARM_WIDTH/2, OVERALL_ARM_LENGTH/2), (-ARM_WIDTH/2, OVERALL_ARM_LENGTH/2), (-ARM_WIDTH/2, ARM_WIDTH/2), (-OVERALL_ARM_LENGTH/2, ARM_WIDTH/2), (-OVERALL_ARM_LENGTH/2, -ARM_WIDTH/2), (-ARM_WIDTH/2, -ARM_WIDTH/2)]), THICKNESS), z=THICKNESS/2)
RIB_PITCH = (OVERALL_ARM_LENGTH - 2 * RIB_SPACING) / (RIB_COUNT_PER_ARM - 1)

rib_x = s3d.at(s3d.box("side ribs", RIB_HEIGHT, RIB_WIDTH, THICKNESS), on=s3d.grid(RIB_COUNT_PER_ARM, 1, RIB_PITCH).move(y=ARM_WIDTH/2 + RIB_HEIGHT/2 - OVERLAP))
rib_x_other = s3d.at(s3d.box("opposite side ribs", RIB_HEIGHT, RIB_WIDTH, THICKNESS), on=s3d.grid(RIB_COUNT_PER_ARM, 1, RIB_PITCH).move(y=-ARM_WIDTH/2 - RIB_HEIGHT/2 + OVERLAP))
rib_y = s3d.at(s3d.box("end ribs", RIB_WIDTH, RIB_HEIGHT, THICKNESS), on=s3d.grid(RIB_COUNT_PER_ARM, 1, RIB_PITCH).move(y=ARM_WIDTH/2 + RIB_HEIGHT/2 - OVERLAP))
rib_y = s3d.transform(rib_y, rz=90)
rib_y_other = s3d.at(s3d.box("opposite end ribs", RIB_WIDTH, RIB_HEIGHT, THICKNESS), on=s3d.grid(RIB_COUNT_PER_ARM, 1, RIB_PITCH).move(y=-ARM_WIDTH/2 - RIB_HEIGHT/2 + OVERLAP))
rib_y_other = s3d.transform(rib_y_other, rz=90)
s3d.join(base, rib_x, rib_x_other, rib_y, rib_y_other)
s3d.hole(base, CENTRAL_HOLE_D)
s3d.hole(base, DRILLING_HOLE_D, on=s3d.ring(3, DRILLING_RADIUS))
s3d.chamfer(base, CHAMFER_SIZE, edges="top")