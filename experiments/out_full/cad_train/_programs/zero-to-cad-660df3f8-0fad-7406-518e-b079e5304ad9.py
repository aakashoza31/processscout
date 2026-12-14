import sand3d as s3d

HUB_RADIUS = 20.0
HUB_THICKNESS = 10.0
BLADE_LENGTH = 45.0
BLADE_WIDTH_ROOT = 12.0
BLADE_WIDTH_TIP = 6.0
BLADE_THICKNESS = 8.0
TIP_HOLE_DIAMETER = 4.0
ROOT_FILLET_RADIUS = 0.5
NUM_BLADES = 6
PENETRATION = 2.0

def blade():
    profile = s3d.poly([(HUB_RADIUS - PENETRATION, -BLADE_WIDTH_ROOT / 2), (HUB_RADIUS - PENETRATION, BLADE_WIDTH_ROOT / 2), (HUB_RADIUS + BLADE_LENGTH, BLADE_WIDTH_TIP / 2), (HUB_RADIUS + BLADE_LENGTH, -BLADE_WIDTH_TIP / 2)])
    ob = s3d.extrude("blade", profile, BLADE_THICKNESS)
    ob = s3d.at(ob, z=(HUB_THICKNESS - BLADE_THICKNESS) / 2)
    s3d.hole(ob, TIP_HOLE_DIAMETER, on=(HUB_RADIUS + BLADE_LENGTH, 0))
    return ob

hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_THICKNESS)
s3d.fillet(hub, ROOT_FILLET_RADIUS, edges="all")
blades = s3d.at(blade(), on=s3d.ring(NUM_BLADES, 0))
s3d.join(hub, blades)