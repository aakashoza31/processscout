import sand3d as s3d

OUTER_DIAMETER = 80
WALL_THICKNESS = 6
HOUSING_HEIGHT = 30
POST_DIAMETER = 20
POST_HEIGHT = 12
HOLE_DIAMETER = 6
MOUNTING_HOLE_COUNT = 6
MOUNTING_CIRCLE_RADIUS = 30
CHAMFER_DISTANCE = 1
RIB_THICKNESS = 3
RIB_HEIGHT = 12
RIB_WIDTH = 5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
flange_radius = outer_radius + 10
flange_thickness = 4
rib_center_x = inner_radius + RIB_THICKNESS / 2
post_lower_height = POST_HEIGHT - CHAMFER_DISTANCE

housing = s3d.tube("Housing", OUTER_DIAMETER, 2 * inner_radius, HOUSING_HEIGHT)
flange = s3d.at(s3d.cylinder("Flange", 2 * flange_radius, flange_thickness), z=HOUSING_HEIGHT)
s3d.join(housing, flange)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=rib_center_x, z=HOUSING_HEIGHT / 2)
s3d.join(housing, rib)
post = s3d.at(s3d.cylinder("Post", POST_DIAMETER, post_lower_height), z=HOUSING_HEIGHT + flange_thickness)
post_tip = s3d.at(s3d.cone("Post chamfer", POST_DIAMETER, CHAMFER_DISTANCE, d2=POST_DIAMETER - 2 * CHAMFER_DISTANCE), z=HOUSING_HEIGHT + flange_thickness + post_lower_height)
s3d.join(housing, post, post_tip)
s3d.hole(housing, HOLE_DIAMETER, on=s3d.ring(MOUNTING_HOLE_COUNT, MOUNTING_CIRCLE_RADIUS).move(z=HOUSING_HEIGHT + flange_thickness))