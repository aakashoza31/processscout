import sand3d as s3d

SHAFT_DIAMETER = 30.0
CLEARANCE = 2.0
COLLAR_THICKNESS = 8.0
COLLAR_HEIGHT = 12.0
PILOT_HOLE_DIAMETER = 4.0
KNURL_COUNT = 12
KNURL_WIDTH = 4.0
KNURL_HEIGHT = 2.0
KNURL_OVERLAP = 0.2
CHAMFER_DISTANCE = 0.5

inner_radius = SHAFT_DIAMETER / 2 + CLEARANCE
outer_radius = inner_radius + COLLAR_THICKNESS
half_height = COLLAR_HEIGHT / 2
collar = s3d.revolve("collar", [(inner_radius + CHAMFER_DISTANCE, -half_height), (outer_radius - CHAMFER_DISTANCE, -half_height), (outer_radius, -half_height + CHAMFER_DISTANCE), (outer_radius, half_height - CHAMFER_DISTANCE), (outer_radius - CHAMFER_DISTANCE, half_height), (inner_radius + CHAMFER_DISTANCE, half_height), (inner_radius, half_height - CHAMFER_DISTANCE), (inner_radius, -half_height + CHAMFER_DISTANCE)])
tooth = s3d.box("knurl tooth", KNURL_HEIGHT, KNURL_WIDTH, COLLAR_HEIGHT)
teeth = s3d.at(tooth, on=s3d.ring(KNURL_COUNT, outer_radius + KNURL_HEIGHT / 2 - KNURL_OVERLAP), z=0, anchor="bottom")
s3d.join(collar, teeth)
s3d.transform(collar, z=half_height)
