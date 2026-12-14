import sand3d as s3d

CAP_OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
CAP_HEIGHT = 40.0
LIP_THICKNESS = 3.0
LIP_HEIGHT = 5.0
RIB_COUNT = 12
RIB_WIDTH = 4.0
RIB_PROTRUSION = 2.0
RIB_HEIGHT_FRACTION = 0.6
RIB_BOTTOM_OFFSET = 3.0
CLEARANCE = -0.2

outer_radius = CAP_OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
rib_height = CAP_HEIGHT * RIB_HEIGHT_FRACTION
rib_center_radius = inner_radius - RIB_PROTRUSION / 2 - CLEARANCE
rib_center_z = RIB_BOTTOM_OFFSET + rib_height / 2

cap = s3d.tube("cap", CAP_OUTER_DIAMETER, inner_radius * 2, CAP_HEIGHT)
lip = s3d.at(s3d.cylinder("lip", CAP_OUTER_DIAMETER + 2 * LIP_THICKNESS, LIP_HEIGHT), z=CAP_HEIGHT - LIP_HEIGHT)
s3d.join(cap, lip)
rib = s3d.at(s3d.box("rib", RIB_PROTRUSION, RIB_WIDTH, rib_height), z=rib_center_z)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(cap, ribs)