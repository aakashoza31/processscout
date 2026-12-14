import sand3d as s3d
HUB_DIAMETER = 30.0
HUB_LENGTH = 10.0
STEP_DIAMETER = 45.0
STEP_LENGTH = 5.0
RIM_DIAMETER = 80.0
RIM_WIDTH = 15.0
BORE_DIAMETER = 12.0
CHAMFER_DIST = 0.5
SET_SCREW_WIDTH = 5.0
SET_SCREW_DEPTH = 6.0
TOOTH_WIDTH = 6.0
TOOTH_HEIGHT = 4.0
TOOTH_DEPTH = 3.0
RIB_COUNT = 12
hub_radius = HUB_DIAMETER / 2
step_radius = STEP_DIAMETER / 2
rim_radius = RIM_DIAMETER / 2
total_height = HUB_LENGTH + STEP_LENGTH + RIM_WIDTH
mid_z = HUB_LENGTH + STEP_LENGTH + RIM_WIDTH / 2
profile = [(BORE_DIAMETER / 2, 0), (hub_radius, 0), (hub_radius, HUB_LENGTH), (step_radius, HUB_LENGTH), (step_radius, HUB_LENGTH + STEP_LENGTH), (rim_radius, HUB_LENGTH + STEP_LENGTH), (rim_radius, total_height - CHAMFER_DIST), (rim_radius - CHAMFER_DIST, total_height), (BORE_DIAMETER / 2 + CHAMFER_DIST, total_height), (BORE_DIAMETER / 2, total_height - CHAMFER_DIST)]
solid = s3d.revolve("Stepped hub", profile)
screw_cutter = s3d.at(s3d.box("Set screw cutter", SET_SCREW_DEPTH + CHAMFER_DIST, SET_SCREW_WIDTH, SET_SCREW_DEPTH), x=hub_radius - SET_SCREW_DEPTH / 2 + CHAMFER_DIST / 2, z=(HUB_LENGTH - SET_SCREW_DEPTH) / 2)
s3d.cut(solid, screw_cutter)
tooth_cutter = s3d.at(s3d.box("Rim tooth cutter", TOOTH_DEPTH, TOOTH_WIDTH, TOOTH_HEIGHT), z=mid_z - TOOTH_HEIGHT / 2)
tooth_cutters = s3d.at(tooth_cutter, on=s3d.ring(RIB_COUNT, rim_radius + TOOTH_DEPTH / 2))
s3d.cut(solid, tooth_cutters)
