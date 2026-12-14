import sand3d as s3d

HUB_RADIUS = 20.0
HUB_THICKNESS = 6.0
BORE_DIAMETER = 6.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_RADIUS = 30.0
BLADE_LENGTH = 30.0
BLADE_WIDTH_ROOT = 8.0
BLADE_WIDTH_TIP = 4.0
BLADE_THICKNESS = 6.0
BLADE_PITCH_ANGLE = 12.0
NUMBER_OF_BLADES = 6
CHAMFER_SIZE = 0.5
OVERLAP = 1.5

hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_THICKNESS)
s3d.hole(hub, BORE_DIAMETER)

def blade(angle):
    profile = s3d.poly([(HUB_RADIUS - OVERLAP, -BLADE_WIDTH_ROOT / 2), (HUB_RADIUS + BLADE_LENGTH, -BLADE_WIDTH_TIP / 2), (HUB_RADIUS + BLADE_LENGTH, BLADE_WIDTH_TIP / 2), (HUB_RADIUS - OVERLAP, BLADE_WIDTH_ROOT / 2)])
    part = s3d.extrude("blade", profile, BLADE_THICKNESS)
    part = s3d.at(part, ry=BLADE_PITCH_ANGLE, rz=angle)
    return s3d.chamfer(part, CHAMFER_SIZE)

blades = [blade(i * 360 / NUMBER_OF_BLADES) for i in range(NUMBER_OF_BLADES)]
s3d.join(hub, *blades)