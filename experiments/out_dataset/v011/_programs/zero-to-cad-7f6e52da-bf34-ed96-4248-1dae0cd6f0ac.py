import sand3d as s3d

OUTER_RADIUS = 35.0
WALL_THICKNESS = 2.0
LID_HEIGHT = 5.0
INTERNAL_FILLET = 0.8
RIB_THICKNESS = 1.5
RIB_HEIGHT = 2.0
FASTENER_COUNT = 8
FASTENER_DIAMETER = 2.5
CBORE_DIAMETER = 5.0
CBORE_DEPTH = 3.0
CHAMFER = 0.3

inner_radius = OUTER_RADIUS - WALL_THICKNESS
rib_outer_radius = OUTER_RADIUS + RIB_THICKNESS
rib_inner_radius = OUTER_RADIUS - WALL_THICKNESS / 2
fastener_radius = rib_outer_radius - RIB_THICKNESS / 2
rib_base_z = LID_HEIGHT - 0.5
total_height = LID_HEIGHT + RIB_HEIGHT - 0.5

base = s3d.tube("ParametricLidRing", 2 * OUTER_RADIUS, 2 * inner_radius, LID_HEIGHT)
s3d.soften(base, INTERNAL_FILLET)
rib = s3d.tube("Raised annular rib", 2 * rib_outer_radius, 2 * rib_inner_radius, RIB_HEIGHT)
rib = s3d.at(rib, z=rib_base_z)
s3d.chamfer(rib, CHAMFER, angle=45)
s3d.join(base, rib)
s3d.hole(base, FASTENER_DIAMETER, on=s3d.ring(FASTENER_COUNT, fastener_radius), cbore=(CBORE_DIAMETER, CBORE_DEPTH))