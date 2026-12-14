import sand3d as s3d

HUB_RADIUS = 20.0
HUB_THICKNESS = 8.0
BLADE_LENGTH = 45.0
BLADE_ROOT_WIDTH = 12.0
BLADE_TIP_WIDTH = 4.0
BLADE_THICKNESS = 8.0
BLADE_CHAMFER = 1.0
NUM_BLADES = 6
HOLE_DIA = 4.0
HOLE_RADIUS = 12.0
ROOT_OVERLAP = 1.0

hub = s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_THICKNESS)
blade_profile = s3d.poly([
    (HUB_RADIUS - ROOT_OVERLAP, -BLADE_ROOT_WIDTH / 2),
    (BLADE_LENGTH, -BLADE_TIP_WIDTH / 2),
    (BLADE_LENGTH, BLADE_TIP_WIDTH / 2),
    (HUB_RADIUS - ROOT_OVERLAP, BLADE_ROOT_WIDTH / 2),
], chamfer=BLADE_CHAMFER)
blade = s3d.extrude("Blade", blade_profile, BLADE_THICKNESS)
blades = s3d.at(blade, on=s3d.ring(NUM_BLADES, 0))
s3d.join(hub, blades)
s3d.hole(hub, HOLE_DIA, on=s3d.ring(4, HOLE_RADIUS))