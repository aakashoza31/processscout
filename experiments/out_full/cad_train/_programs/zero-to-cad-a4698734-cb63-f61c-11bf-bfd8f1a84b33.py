import sand3d as s3d

HUB_RADIUS = 20.0
HUB_THICKNESS = 10.0
CENTRAL_SHAFT_RADIUS = 5.0
MOUNT_HOLE_RADIUS = 2.0
MOUNT_HOLE_CIRCLE_RADIUS = 12.0
BLADE_CHORD = 60.0
BLADE_WIDTH = 20.0
BLADE_THICKNESS = 5.0
UPSTREAM_CHAMFER = 2.0
REAR_FILLET_RADIUS = 2.0
BLADE_COUNT = 4
BLADE_OVERLAP = 1.0
BLADE_JOIN_OVERLAP = BLADE_THICKNESS / 1000.0
BLADE_BASE_Z = HUB_THICKNESS - BLADE_JOIN_OVERLAP

hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_THICKNESS)
s3d.hole(hub, CENTRAL_SHAFT_RADIUS * 2)
s3d.hole(hub, MOUNT_HOLE_RADIUS * 2, on=s3d.ring(4, MOUNT_HOLE_CIRCLE_RADIUS))
blade_end_x = BLADE_CHORD
half_width = BLADE_WIDTH / 2.0
blade_profile = s3d.poly([
    (0, -half_width + UPSTREAM_CHAMFER),
    (UPSTREAM_CHAMFER, -half_width),
    (blade_end_x - REAR_FILLET_RADIUS, -half_width),
    s3d.tangent_arc((blade_end_x, -half_width + REAR_FILLET_RADIUS)),
    (blade_end_x, half_width - REAR_FILLET_RADIUS),
    s3d.tangent_arc((blade_end_x - REAR_FILLET_RADIUS, half_width)),
    (UPSTREAM_CHAMFER, half_width),
    (0, half_width - UPSTREAM_CHAMFER),
])
blade = s3d.extrude("blade", blade_profile, BLADE_THICKNESS)
blade = s3d.at(blade, x=HUB_RADIUS - BLADE_OVERLAP, z=BLADE_BASE_Z)
blades = s3d.at(blade, on=s3d.ring(BLADE_COUNT, 0))
s3d.join(hub, blades)