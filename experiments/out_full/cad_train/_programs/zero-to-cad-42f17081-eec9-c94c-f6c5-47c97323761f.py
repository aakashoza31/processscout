import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
SHELL_THICKNESS = 4.0
BASE_HEIGHT = 5.0
FLANGE_HEIGHT = 2.0
RIB_HEIGHT = 3.0
FILLET_RADIUS = 0.3
inner_radius = INNER_DIAMETER / 2
outer_radius = OUTER_DIAMETER / 2
outer_wall_radius = inner_radius + SHELL_THICKNESS
body = s3d.cone("tapered base", INNER_DIAMETER, BASE_HEIGHT, d2=outer_wall_radius * 2)
flange = s3d.at(s3d.cylinder("flange", OUTER_DIAMETER, FLANGE_HEIGHT), z=BASE_HEIGHT)
rib = s3d.at(s3d.cylinder("inner rib", outer_wall_radius * 2, RIB_HEIGHT), z=BASE_HEIGHT)
s3d.join(body, flange, rib)
s3d.hole(body, INNER_DIAMETER)
s3d.fillet(body, FILLET_RADIUS)