import sand3d as s3d

BEAM_LENGTH = 80.0
BEAM_HEIGHT = 40.0
FLANGE_VERTICAL = 12.0
WEB_THICKNESS = 3.0
FLANGE_THICKNESS = 6.0
SHELL_THICKNESS = 1.5
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = FLANGE_THICKNESS

outer_x = WEB_THICKNESS + FLANGE_THICKNESS
half_height = BEAM_HEIGHT / 2
inner_flange = FLANGE_VERTICAL / 2
beam = s3d.extrude("Beam", s3d.poly([(-outer_x,-half_height),(outer_x,-half_height),(outer_x,-inner_flange),(WEB_THICKNESS,-inner_flange),(WEB_THICKNESS,inner_flange),(outer_x,inner_flange),(outer_x,half_height),(-outer_x,half_height),(-outer_x,inner_flange),(-WEB_THICKNESS,inner_flange),(-WEB_THICKNESS,-inner_flange),(-outer_x,-inner_flange)]), BEAM_LENGTH)
s3d.chamfer(beam, CHAMFER_DISTANCE, edges="side")
inner_half_width = outer_x - SHELL_THICKNESS
inner_outer_y = half_height - SHELL_THICKNESS
flange_inner_y = inner_flange + SHELL_THICKNESS
cavity_length = BEAM_LENGTH - 2*SHELL_THICKNESS
upper = s3d.at(s3d.box("Upper flange cavity", 2*inner_half_width, inner_outer_y-flange_inner_y, cavity_length), y=(inner_outer_y+flange_inner_y)/2, z=SHELL_THICKNESS)
lower = s3d.at(s3d.box("Lower flange cavity", 2*inner_half_width, inner_outer_y-flange_inner_y, cavity_length), y=-(inner_outer_y+flange_inner_y)/2, z=SHELL_THICKNESS)
web = s3d.at(s3d.box("Web cavity", 2*(WEB_THICKNESS-SHELL_THICKNESS), FLANGE_VERTICAL-2*SHELL_THICKNESS, cavity_length), z=SHELL_THICKNESS)
s3d.cut(beam, upper, lower, web)
pocket = s3d.at(s3d.box("End pocket", POCKET_WIDTH, POCKET_DEPTH, POCKET_DEPTH), z=BEAM_LENGTH-POCKET_DEPTH)
s3d.cut(beam, pocket)
hole_depth = FLANGE_VERTICAL + 2*SHELL_THICKNESS
hole = s3d.at(s3d.cylinder("Flange hole", HOLE_DIAMETER, hole_depth), y=half_height-hole_depth/2, rx=90)
s3d.cut(beam, s3d.at(hole, on=s3d.grid(1, 3, 0, HOLE_SPACING).move(z=10)))