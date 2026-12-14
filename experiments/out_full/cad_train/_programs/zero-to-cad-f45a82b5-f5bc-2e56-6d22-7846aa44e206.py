import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 30.0
LEG_THICKNESS = 6.0
WALL_THICKNESS = 1.5
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 20.0
CHAMFER_SIZE = 0.8
POCKET_WIDTH = 12.0
POCKET_DEPTH = 8.0

bar = s3d.extrude("cross", s3d.poly([(-LEG_THICKNESS/2,-LEG_LENGTH/2), (LEG_THICKNESS/2,-LEG_LENGTH/2), (LEG_THICKNESS/2,-LEG_THICKNESS/2), (LEG_LENGTH/2,-LEG_THICKNESS/2), (LEG_LENGTH/2,LEG_THICKNESS/2), (LEG_THICKNESS/2,LEG_THICKNESS/2), (LEG_THICKNESS/2,LEG_LENGTH/2), (-LEG_THICKNESS/2,LEG_LENGTH/2), (-LEG_THICKNESS/2,LEG_THICKNESS/2), (-LEG_LENGTH/2,LEG_THICKNESS/2), (-LEG_LENGTH/2,-LEG_THICKNESS/2), (-LEG_THICKNESS/2,-LEG_THICKNESS/2)]), LEG_WIDTH)
s3d.pocket(bar, s3d.rect(POCKET_WIDTH, POCKET_WIDTH), depth=POCKET_DEPTH)
inner_half_width = LEG_THICKNESS/2 - WALL_THICKNESS
inner_half_length = LEG_LENGTH/2 - WALL_THICKNESS
cavity = s3d.extrude("inner cavity", s3d.poly([(-inner_half_width,-inner_half_length), (inner_half_width,-inner_half_length), (inner_half_width,-inner_half_width), (inner_half_length,-inner_half_width), (inner_half_length,inner_half_width), (inner_half_width,inner_half_width), (inner_half_width,inner_half_length), (-inner_half_width,inner_half_length), (-inner_half_width,inner_half_width), (-inner_half_length,inner_half_width), (-inner_half_length,-inner_half_width), (-inner_half_width,-inner_half_width)]), LEG_WIDTH-2*WALL_THICKNESS)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(bar, cavity)
s3d.chamfer(bar, CHAMFER_SIZE, angle=1.0)
s3d.hole(bar, HOLE_DIAMETER, on=s3d.ring(2, LEG_LENGTH/2-HOLE_OFFSET, angle=180).move(z=LEG_WIDTH/2))
s3d.hole(bar, HOLE_DIAMETER, on=s3d.ring(2, LEG_LENGTH/2-HOLE_OFFSET, start=90, angle=180).move(z=LEG_WIDTH/2))