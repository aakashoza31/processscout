import sand3d as s3d

HUB_RADIUS = 20.0
HUB_HEIGHT = 8.0
BLADE_LENGTH = 40.0
BLADE_ROOT_WIDTH = 15.0
BLADE_TIP_WIDTH = 5.0
BLADE_OVERLAP = 1.0
BOLT_HOLE_DIA = 4.0
BOLT_PATTERN_RADIUS = 10.0
NUM_BLADES = 4
CHAMFER_SIZE = 0.5

blade_start_x = HUB_RADIUS - BLADE_OVERLAP
blade_end_x = blade_start_x + BLADE_LENGTH

def blade():
    profile = s3d.poly([(blade_start_x, -BLADE_ROOT_WIDTH / 2), (blade_end_x, -BLADE_TIP_WIDTH / 2), (blade_end_x, BLADE_TIP_WIDTH / 2), (blade_start_x, BLADE_ROOT_WIDTH / 2)])
    part = s3d.extrude("blade", profile, HUB_HEIGHT)
    s3d.chamfer(part, CHAMFER_SIZE)
    return part

hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
blades = s3d.at(blade(), z=-HUB_HEIGHT / 2, on=s3d.ring(NUM_BLADES, 0))
s3d.join(hub, blades)
s3d.hole(hub, BOLT_HOLE_DIA, on=s3d.ring(NUM_BLADES, BOLT_PATTERN_RADIUS))