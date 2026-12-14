import sand3d as s3d

WIRE_DIAMETER = 5.0
WIRE_LENGTH = 80.0
CLIP_THICKNESS = 2.0
CLIP_HEIGHT = 10.0
FILLET_RADIUS = 0.5
CLEARANCE = 0.2
RIB_HEIGHT = 2.0
RIB_OFFSET = 1.0

wire_radius = WIRE_DIAMETER / 2
clip_radius = wire_radius + CLIP_THICKNESS / 2 + CLEARANCE
clip_inner_radius = clip_radius - CLIP_THICKNESS / 2
clip_outer_radius = clip_radius + CLIP_THICKNESS / 2
fusion_center = clip_radius / 2
rib_width = CLIP_THICKNESS / 2
rib_span = CLIP_HEIGHT / 4
clip_bottom = WIRE_LENGTH
rib_bottom = WIRE_LENGTH - RIB_OFFSET

wire = s3d.cylinder("wire", WIRE_DIAMETER, WIRE_LENGTH)
# A half-annular profile open toward +X, with ends on the X axis.
clip_profile = s3d.poly([
    s3d.arc(center=(0, 0), r=clip_outer_radius, start=0, end=180),
    ( -clip_inner_radius, 0),
    s3d.arc(center=(0, 0), r=clip_inner_radius, start=180, end=0),
    (clip_outer_radius, 0),
])
clip = s3d.at(s3d.extrude("clip", clip_profile, CLIP_HEIGHT), z=clip_bottom)
fusion = s3d.at(s3d.cylinder("fusion", WIRE_DIAMETER, CLIP_THICKNESS), x=fusion_center, z=WIRE_LENGTH)
rib = s3d.at(s3d.box("rib", rib_width, rib_span, RIB_HEIGHT), x=clip_radius, z=rib_bottom)
s3d.join(wire, clip, fusion, rib)