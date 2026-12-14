import sand3d as s3d

CORNER_LENGTH = 70.0
CORNER_WIDTH = 70.0
PLATE_THICKNESS = 10.0
RIB_WIDTH = 20.0
RIB_THICKNESS = 12.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 15.0
CHAMFER_SIZE = 1.0

outer = s3d.box("Outer plate", CORNER_LENGTH, CORNER_WIDTH, PLATE_THICKNESS)
inner_length = CORNER_LENGTH - PLATE_THICKNESS
inner_width = CORNER_WIDTH - PLATE_THICKNESS
opening = s3d.at(s3d.box("Opening cutter", inner_length, inner_width, PLATE_THICKNESS * 2), z=-PLATE_THICKNESS / 2)
s3d.cut(outer, opening)
rib_center_x = PLATE_THICKNESS + RIB_WIDTH / 2
rib_center_y = PLATE_THICKNESS + RIB_THICKNESS / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, PLATE_THICKNESS), x=rib_center_x, y=rib_center_y)
s3d.join(outer, rib)
s3d.chamfer(outer, CHAMFER_SIZE, edges="side")
hole_center_x = PLATE_THICKNESS + HOLE_OFFSET
hole_center_y = PLATE_THICKNESS + HOLE_OFFSET
s3d.hole(outer, HOLE_DIAMETER, on=(hole_center_x, hole_center_y))