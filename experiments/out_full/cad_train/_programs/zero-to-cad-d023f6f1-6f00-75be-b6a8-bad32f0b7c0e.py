import sand3d as s3d

OVERALL_LENGTH = 80
FRONT_CHAMFER = 5
OUTER_DIAMETER = 40
WALL_THICKNESS = 5
STEP1_LENGTH = 30
STEP1_INNER_DIAMETER = 20
STEP2_LENGTH = 20
STEP2_INNER_DIAMETER = 12
RIB_HEIGHT = 6
RIB_THICKNESS = 4
NUM_RIBS = 6
CHAMFER_SIZE = 2
RIB_OVERLAP = 0.5

height = OVERALL_LENGTH - FRONT_CHAMFER
step_z = height - STEP2_LENGTH
chamfer_z = height - CHAMFER_SIZE
outer_radius = OUTER_DIAMETER / 2
inner_radius_step1 = STEP1_INNER_DIAMETER / 2
inner_radius_step2 = STEP2_INNER_DIAMETER / 2
rib_profile_width = RIB_HEIGHT + 2 * RIB_OVERLAP
rib_center_x = outer_radius + RIB_HEIGHT / 2
housing = s3d.revolve("Housing", [(outer_radius, 0), (outer_radius, chamfer_z), (outer_radius - CHAMFER_SIZE, height), (inner_radius_step2 + CHAMFER_SIZE, height), (inner_radius_step2, chamfer_z), (inner_radius_step2, step_z), (inner_radius_step1, step_z), (inner_radius_step1, 0)])
rib = s3d.box("Rib", rib_profile_width, RIB_THICKNESS, height)
ribs = s3d.at(rib, on=s3d.ring(NUM_RIBS, rib_center_x))
s3d.join(housing, ribs)
