import sand3d as s3d

INNER_DIAMETER = 36.0
COLLAR_LENGTH = 20.0
OUTER_DIAMETER = 52.0
LIP_RADIUS = 0.5
KNURL_HEIGHT = 0.8
RIB_WIDTH = 1.0
KNURL_COUNT = 12
CHAMFER_SIZE = 0.5
PENETRATION = 0.2

inner_radius = INNER_DIAMETER / 2
outer_radius = OUTER_DIAMETER / 2
wall_thickness = outer_radius - inner_radius
arc_center_radius = inner_radius + wall_thickness / 2
arc_center_height = LIP_RADIUS
arc_radius = wall_thickness / 2
collar_profile = s3d.poly([(inner_radius, 0), (inner_radius, LIP_RADIUS), s3d.arc(center=(arc_center_radius, arc_center_height), r=arc_radius, start=180, end=0), (outer_radius, COLLAR_LENGTH - CHAMFER_SIZE), (outer_radius - CHAMFER_SIZE, COLLAR_LENGTH), (inner_radius + CHAMFER_SIZE, COLLAR_LENGTH), (inner_radius, COLLAR_LENGTH - CHAMFER_SIZE)])
collar = s3d.revolve("Collar", collar_profile)
rib_center_radius = outer_radius - RIB_WIDTH / 2 + PENETRATION
rib = s3d.box("Rib", RIB_WIDTH, COLLAR_LENGTH, KNURL_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(KNURL_COUNT, rib_center_radius), z=(COLLAR_LENGTH - KNURL_HEIGHT) / 2)
s3d.join(collar, ribs)