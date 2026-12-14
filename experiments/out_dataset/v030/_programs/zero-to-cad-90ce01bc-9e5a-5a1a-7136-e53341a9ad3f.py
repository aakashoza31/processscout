import sand3d as s3d

OUTER_DIAMETER = 70
WALL_THICKNESS = 2
LENGTH = 40
FLANGE_THICKNESS = 5
FLANGE_DIAMETER = 90
STUD_HOLE_DIA = 8
STUD_PATTERN_RADIUS = 25
CHAMFER_SIZE = 0.5
RIB_WIDTH = 3
RIB_HEIGHT = 2

outer_radius = OUTER_DIAMETER / 2
inner_diameter = OUTER_DIAMETER - 2 * WALL_THICKNESS
body = s3d.at(s3d.cylinder("outer body", OUTER_DIAMETER, LENGTH), z=FLANGE_THICKNESS)
upper_flange = s3d.at(s3d.cylinder("upper flange", FLANGE_DIAMETER, FLANGE_THICKNESS), z=LENGTH + FLANGE_THICKNESS)
lower_flange = s3d.cylinder("lower flange", FLANGE_DIAMETER, FLANGE_THICKNESS)
outer = s3d.join(body, upper_flange, lower_flange)
inner = s3d.cylinder("bore", inner_diameter, LENGTH + 2 * FLANGE_THICKNESS)
outer = s3d.cut(outer, inner)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, LENGTH)
ribs = s3d.at(rib, on=s3d.ring(4, outer_radius + RIB_HEIGHT / 2, on=s3d.Frame((0, 0, FLANGE_THICKNESS + LENGTH / 2))))
s3d.join(outer, ribs)
s3d.chamfer(outer, CHAMFER_SIZE, angle=30)