import sand3d as s3d

BLADE_LENGTH = 80.0
BLADE_CHORD_ROOT = 20.0
BLADE_CHORD_TIP = 8.0
THICKNESS_ROOT = 6.0
THICKNESS_TIP = 2.0
TWIST_ANGLE = 30.0
ROOT_FILLET = 1.0
TIP_FILLET = 0.5
HUB_RADIUS = 10.0
HUB_HEIGHT = BLADE_LENGTH * 0.15
ROOT_BLEND_RADIUS = 2.0
NUM_BLADES = 5

hub = s3d.at(s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_HEIGHT), z=0)
blend = s3d.at(s3d.cylinder("RootBlend", ROOT_BLEND_RADIUS * 2, BLADE_LENGTH * 0.2), z=4)
assembly = s3d.join(hub, blend)
root = s3d.at(s3d.rect(BLADE_CHORD_ROOT, THICKNESS_ROOT, r=ROOT_FILLET), z=12)
tip = s3d.at(s3d.rect(BLADE_CHORD_TIP, THICKNESS_TIP, r=TIP_FILLET), z=12 + BLADE_LENGTH, rz=TWIST_ANGLE)
blade = s3d.loft("Blade", root, tip)
blades = s3d.at(blade, on=s3d.ring(NUM_BLADES, 0))
s3d.join(assembly, blades)