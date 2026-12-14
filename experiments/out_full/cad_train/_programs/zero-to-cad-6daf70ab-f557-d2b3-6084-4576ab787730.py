import sand3d as s3d
OUTER_DIAMETER = 30.0
WALL_THICKNESS = 3.0
TOTAL_HEIGHT = 20.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB1_CENTER_Z = 6.0
RIB2_CENTER_Z = 14.0
PILOT_HOLE_DIAMETER = 2.0
COUNTERSINK_DIAMETER = 6.0
COUNTERSINK_DEPTH = 3.0
COUNTERSINK_ANGLE = 82
COUNTERSINK_OFFSET = 8.0
TOP_CHAMFER = 0.5
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
body = s3d.tube("Spacer", OUTER_DIAMETER, 2 * inner_radius, TOTAL_HEIGHT)
rib_profile = s3d.circle(2 * (inner_radius + RIB_THICKNESS))
rib1 = s3d.extrude("Rib lower", rib_profile, RIB_HEIGHT)
rib1 = s3d.at(rib1, z=RIB1_CENTER_Z - RIB_HEIGHT / 2)
rib2 = s3d.extrude("Rib upper", s3d.circle(2 * (inner_radius + RIB_THICKNESS)), RIB_HEIGHT)
rib2 = s3d.at(rib2, z=RIB2_CENTER_Z - RIB_HEIGHT / 2)
s3d.join(body, rib1, rib2)
s3d.hole(body, COUNTERSINK_DIAMETER, on=[(0, 0), (COUNTERSINK_OFFSET, 0), (-COUNTERSINK_OFFSET, 0), (0, COUNTERSINK_OFFSET), (0, -COUNTERSINK_OFFSET)])
s3d.chamfer(body, TOP_CHAMFER, edges="top")