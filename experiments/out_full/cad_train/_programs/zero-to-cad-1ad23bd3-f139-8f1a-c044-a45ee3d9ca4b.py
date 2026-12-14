import sand3d as s3d

CROSS_ARM_LENGTH = 80.0
CROSS_ARM_WIDTH = 30.0
MATERIAL_THICKNESS = 12.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 6.0
TAP_DIAMETER = 6.0
CHAMFER_DIST = 0.8

body = s3d.extrude("Cross body", s3d.poly([(-CROSS_ARM_WIDTH / 2, -CROSS_ARM_LENGTH / 2), (CROSS_ARM_WIDTH / 2, -CROSS_ARM_LENGTH / 2), (CROSS_ARM_WIDTH / 2, -CROSS_ARM_WIDTH / 2), (CROSS_ARM_LENGTH / 2, -CROSS_ARM_WIDTH / 2), (CROSS_ARM_LENGTH / 2, CROSS_ARM_WIDTH / 2), (CROSS_ARM_WIDTH / 2, CROSS_ARM_WIDTH / 2), (CROSS_ARM_WIDTH / 2, CROSS_ARM_LENGTH / 2), (-CROSS_ARM_WIDTH / 2, CROSS_ARM_LENGTH / 2), (-CROSS_ARM_WIDTH / 2, CROSS_ARM_WIDTH / 2), (-CROSS_ARM_LENGTH / 2, CROSS_ARM_WIDTH / 2), (-CROSS_ARM_LENGTH / 2, -CROSS_ARM_WIDTH / 2), (-CROSS_ARM_WIDTH / 2, -CROSS_ARM_WIDTH / 2)], chamfer=CHAMFER_DIST), MATERIAL_THICKNESS)
inner_length = CROSS_ARM_LENGTH - 2 * WALL_THICKNESS
inner_width = CROSS_ARM_WIDTH - 2 * WALL_THICKNESS
cavity = s3d.extrude("Interior cavity", s3d.poly([(-inner_width / 2, -inner_length / 2), (inner_width / 2, -inner_length / 2), (inner_width / 2, -inner_width / 2), (inner_length / 2, -inner_width / 2), (inner_length / 2, inner_width / 2), (inner_width / 2, inner_width / 2), (inner_width / 2, inner_length / 2), (-inner_width / 2, inner_length / 2), (-inner_width / 2, inner_width / 2), (-inner_length / 2, inner_width / 2), (-inner_length / 2, -inner_width / 2), (-inner_width / 2, -inner_width / 2)], chamfer=CHAMFER_DIST), MATERIAL_THICKNESS - 2 * WALL_THICKNESS)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, TAP_DIAMETER, depth=MATERIAL_THICKNESS + 2 * WALL_THICKNESS)
rib_length = CROSS_ARM_LENGTH - 2 * WALL_THICKNESS
rib = s3d.box("Internal rib", RIB_WIDTH, rib_length, RIB_HEIGHT)
s3d.at(rib, z=WALL_THICKNESS)
rib_cross = s3d.copy(rib)
s3d.at(rib_cross, rx=0, rz=90)
s3d.join(body, rib, rib_cross)