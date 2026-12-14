import sand3d as s3d

HUB_RADIUS = 30.0
HUB_THICKNESS = 10.0
SHAFT_DIAMETER = 10.0
BLADE_TIP_RADIUS = 55.0
BLADE_THICKNESS = 2.0
BLADE_ROOT_HALF_WIDTH = 5.0
NUM_BLADES = 3
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_RADIUS = 20.0

hub = s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_THICKNESS)
s3d.hole(hub, SHAFT_DIAMETER)
s3d.hole(hub, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_RADIUS))

blade_length = BLADE_TIP_RADIUS - HUB_RADIUS + 2 * BLADE_ROOT_HALF_WIDTH
blade = s3d.extrude("Blade", s3d.slot(blade_length, 2 * BLADE_ROOT_HALF_WIDTH), BLADE_THICKNESS)
blade = s3d.at(blade, x=(HUB_RADIUS + BLADE_TIP_RADIUS) / 2, z=HUB_THICKNESS)
s3d.chamfer(blade, CHAMFER_SIZE)
blades = s3d.at(blade, on=s3d.ring(NUM_BLADES, 0))
s3d.join(hub, blades)