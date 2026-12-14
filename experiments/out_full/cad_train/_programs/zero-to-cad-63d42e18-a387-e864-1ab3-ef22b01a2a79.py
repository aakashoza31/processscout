import sand3d as s3d

ARM_LENGTH = 40.0
ARM_WIDTH = 20.0
WALL_THICKNESS = 2.0
EXTRUDE_DEPTH = 10.0
FILLET_RADIUS = 1.5
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 3.3
HOLE_OFFSET_ALONG = 5.0
HOLE_OFFSET_FROM_CORNER = WALL_THICKNESS + 2.0

outer = s3d.extrude("outer", s3d.poly([(-ARM_LENGTH/2, -ARM_WIDTH/2), (-ARM_WIDTH/2, -ARM_WIDTH/2), (-ARM_WIDTH/2, -ARM_LENGTH/2), (ARM_WIDTH/2, -ARM_LENGTH/2), (ARM_WIDTH/2, -ARM_WIDTH/2), (ARM_LENGTH/2, -ARM_WIDTH/2), (ARM_LENGTH/2, ARM_WIDTH/2), (ARM_WIDTH/2, ARM_WIDTH/2), (ARM_WIDTH/2, ARM_LENGTH/2), (-ARM_WIDTH/2, ARM_LENGTH/2), (-ARM_WIDTH/2, ARM_WIDTH/2), (-ARM_LENGTH/2, ARM_WIDTH/2)]), EXTRUDE_DEPTH)
inner_length = ARM_LENGTH - 2 * WALL_THICKNESS
inner_width = ARM_WIDTH - 2 * WALL_THICKNESS
inner = s3d.extrude("inner", s3d.poly([(-inner_length/2, -inner_width/2), (-inner_width/2, -inner_width/2), (-inner_width/2, -inner_length/2), (inner_width/2, -inner_length/2), (inner_width/2, -inner_width/2), (inner_length/2, -inner_width/2), (inner_length/2, inner_width/2), (inner_width/2, inner_width/2), (inner_width/2, inner_length/2), (-inner_width/2, inner_length/2), (-inner_width/2, inner_width/2), (-inner_length/2, inner_width/2)]), EXTRUDE_DEPTH)
s3d.transform(inner, z=WALL_THICKNESS)
s3d.cut(outer, inner)
hole_x = -(ARM_LENGTH / 2 - HOLE_OFFSET_FROM_CORNER)
hole = s3d.cylinder("hole_tool", HOLE_DIAMETER, EXTRUDE_DEPTH + 2 * WALL_THICKNESS)
s3d.at(hole, x=hole_x, y=-ARM_WIDTH/2, z=HOLE_OFFSET_ALONG, rx=-90)
s3d.cut(outer, hole)
s3d.fillet(outer, FILLET_RADIUS, edges="side")
