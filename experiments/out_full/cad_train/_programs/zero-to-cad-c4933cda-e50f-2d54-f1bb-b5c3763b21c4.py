import sand3d as s3d
CROSS_ARM_LENGTH = 80
CROSS_ARM_WIDTH = 20
CROSS_THICKNESS = 15
WALL_THICKNESS = 3
THROUGH_HOLE_DIAMETER = 8
COUNTERBORE_DIAMETER = 20
COUNTERBORE_DEPTH = 8
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 1
outer = s3d.join(s3d.extrude("horizontal", s3d.rect(CROSS_ARM_LENGTH, CROSS_ARM_WIDTH), CROSS_THICKNESS), s3d.extrude("vertical", s3d.rect(CROSS_ARM_WIDTH, CROSS_ARM_LENGTH), CROSS_THICKNESS))
s3d.fillet(outer, FILLET_RADIUS, edges="side")
inner_length = CROSS_ARM_LENGTH - 2 * WALL_THICKNESS
inner_width = CROSS_ARM_WIDTH - 2 * WALL_THICKNESS
cavity_height = CROSS_THICKNESS - 2 * WALL_THICKNESS
cavity = s3d.join(s3d.at(s3d.extrude("inner_horizontal", s3d.rect(inner_length, inner_width), cavity_height), z=WALL_THICKNESS), s3d.at(s3d.extrude("inner_vertical", s3d.rect(inner_width, inner_length), cavity_height), z=WALL_THICKNESS))
s3d.cut(outer, cavity)
s3d.hole(outer, THROUGH_HOLE_DIAMETER)
s3d.hole(outer, THROUGH_HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))