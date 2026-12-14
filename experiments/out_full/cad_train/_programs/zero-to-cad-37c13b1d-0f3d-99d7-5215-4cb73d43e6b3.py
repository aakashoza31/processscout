import sand3d as s3d

HUB_RADIUS = 35
HUB_THICKNESS = 10
BLADE_ROOT_RADIUS = HUB_RADIUS
BLADE_TIP_RADIUS = 45
BLADE_HEIGHT = 5
BLADE_ANGLE = 30
NUM_BLADES = 10
CENTRAL_BORE_RADIUS = 8
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_OFFSET = 20
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 4
RIB_DEPTH = 2
RIB_LENGTH = HUB_RADIUS - CENTRAL_BORE_RADIUS - 5

# The following hundredth-mm coordinates are the clipped XY outline of one blade.
BLADE_OUTLINE = [(33.69, -8.57), (34.29, -8.93), (42.98, -11.52), (43.60, -11.16), (43.60, 11.16), (42.98, 11.52), (34.29, 8.93), (33.69, 8.57)]

hub = s3d.cylinder("Impeller", HUB_RADIUS * 2, HUB_THICKNESS)
blade = s3d.extrude("Blade", s3d.poly(BLADE_OUTLINE), BLADE_HEIGHT)
blades = s3d.at(blade, on=s3d.ring(NUM_BLADES, 0))
s3d.join(hub, blades)
s3d.hole(hub, CENTRAL_BORE_RADIUS * 2)
s3d.hole(hub, MOUNT_HOLE_DIA, on=[(MOUNT_HOLE_OFFSET, 0), (-MOUNT_HOLE_OFFSET, 0)])