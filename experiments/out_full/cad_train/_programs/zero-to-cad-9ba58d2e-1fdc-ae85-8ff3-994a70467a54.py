import sand3d as s3d

COUPLER_LENGTH = 80.0
OUTER_DIAMETER = 40.0
WALL_THICKNESS = 5.0
RIB_COUNT = 6
RIB_OUTWARD = 5.0
RIB_CIRCUMFERENCE = 4.0
RIB_AXIAL = 30.0
EDGE_CHAMFER = 1.0
OVERLAP = 0.5

inner_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS
outer_radius = OUTER_DIAMETER / 2
rib_center_z = COUPLER_LENGTH / 2
rib_center_radius = outer_radius + RIB_OUTWARD / 2 - OVERLAP

coupler = s3d.revolve("CouplerTube", [(inner_radius, 0), (outer_radius, 0), (outer_radius, COUPLER_LENGTH - EDGE_CHAMFER), (outer_radius - EDGE_CHAMFER, COUPLER_LENGTH), (inner_radius + EDGE_CHAMFER, COUPLER_LENGTH), (inner_radius, COUPLER_LENGTH - EDGE_CHAMFER)])
rib = s3d.box("Rib", RIB_OUTWARD, RIB_CIRCUMFERENCE, RIB_AXIAL)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius), z=rib_center_z - RIB_AXIAL / 2)
s3d.join(coupler, ribs)