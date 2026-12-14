import sand3d as s3d

BLADE_LENGTH = 40
BLADE_ROOT_WIDTH = 12
BLADE_THICKNESS = 6
TIP_CHAMFER_LEN = 5
BLADE_ROOT_OVERLAP = 0.5
HUB_RADIUS = 20
HUB_HEIGHT = 8
SHAFT_DIAMETER = 8
NUMBER_OF_BLADES = 6
CHAMFER_DISTANCE = 1
HUB_CHAMFER = 0.5
BLADE_HOLE_DIA = 2

hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
blade_root_x = HUB_RADIUS - BLADE_ROOT_OVERLAP
blade_tip_x = HUB_RADIUS + BLADE_LENGTH
blade_tip_shoulder_x = blade_tip_x - TIP_CHAMFER_LEN
blade_half_width = BLADE_ROOT_WIDTH / 2
blade = s3d.extrude("blade", s3d.poly([
    (blade_root_x, -blade_half_width),
    (blade_tip_shoulder_x, -blade_half_width),
    (blade_tip_x, 0),
    (blade_tip_shoulder_x, blade_half_width),
    (blade_root_x, blade_half_width),
]), BLADE_THICKNESS)
s3d.hole(blade, BLADE_HOLE_DIA, on=(HUB_RADIUS + BLADE_LENGTH / 2, 0))
blades = s3d.at(blade, on=s3d.ring(NUMBER_OF_BLADES, 0))
s3d.join(hub, blades)
s3d.hole(hub, SHAFT_DIAMETER)