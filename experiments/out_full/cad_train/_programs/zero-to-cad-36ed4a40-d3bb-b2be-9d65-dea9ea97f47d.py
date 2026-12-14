import sand3d as s3d
HOUSING_LENGTH = 80.0
BASE_DIAMETER = 60.0
TOP_DIAMETER = 40.0
WALL_THICKNESS = 4.0
STEP_HEIGHT = 8.0
RIB_COUNT = 8
RIB_HEIGHT = 6.0
RIB_THICKNESS = 2.0
CAP_THICKNESS = 8.0
CHAMFER_SIZE = 1.0
base_outer_radius = BASE_DIAMETER / 2
base_inner_radius = base_outer_radius - WALL_THICKNESS
top_outer_radius = TOP_DIAMETER / 2
top_inner_radius = top_outer_radius - WALL_THICKNESS
rib_center_radius = base_outer_radius - WALL_THICKNESS / 2
cap_start_z = HOUSING_LENGTH - CAP_THICKNESS
housing = s3d.cone("Housing", BASE_DIAMETER, HOUSING_LENGTH, d2=TOP_DIAMETER)
cavity = s3d.at(s3d.cone("Cavity", 2 * (base_inner_radius + WALL_THICKNESS * CAP_THICKNESS / HOUSING_LENGTH), cap_start_z + WALL_THICKNESS, d2=2 * (top_inner_radius + WALL_THICKNESS * CAP_THICKNESS / HOUSING_LENGTH)), z=-WALL_THICKNESS)
s3d.cut(housing, cavity)
s3d.chamfer(housing, CHAMFER_SIZE, edges="top")
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, HOUSING_LENGTH), on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(housing, ribs)