import sand3d as s3d

COVER_DIAMETER = 80.0
COVER_THICKNESS = 5.0
FLANGE_WIDTH = 10.0
FLANGE_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 4.0
RIB_OFFSET = 6.0
HOLE_CLEARANCE_DIAMETER = 2.8
HOLE_COUNT = 8
HOLE_RADIUS_OFFSET = COVER_DIAMETER / 2.0 - 12.0
CHAMFER_DISTANCE = 0.8

cover_radius = COVER_DIAMETER / 2
flange_radius = cover_radius + FLANGE_WIDTH
rib_outer_radius = cover_radius - RIB_OFFSET
rib_inner_radius = rib_outer_radius - RIB_THICKNESS
rib_vertical_height = RIB_HEIGHT - CHAMFER_DISTANCE
base = s3d.cylinder("cover", COVER_DIAMETER, COVER_THICKNESS)
flange = s3d.tube("flange", flange_radius * 2, COVER_DIAMETER, FLANGE_THICKNESS)
s3d.at(flange, z=0)
s3d.join(base, flange)
rib_profile = [(rib_inner_radius, 0), (rib_outer_radius, 0), (rib_outer_radius, rib_vertical_height), (rib_outer_radius - CHAMFER_DISTANCE, RIB_HEIGHT), (rib_inner_radius + CHAMFER_DISTANCE, RIB_HEIGHT), (rib_inner_radius, rib_vertical_height)]
rib = s3d.revolve("rib", rib_profile)
s3d.transform(rib, z=COVER_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_CLEARANCE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS_OFFSET))