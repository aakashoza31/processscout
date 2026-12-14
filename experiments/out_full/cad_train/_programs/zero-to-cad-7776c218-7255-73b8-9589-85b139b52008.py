import sand3d as s3d

HUB_RADIUS = 30.0
HUB_LENGTH = 15.0
KEY_SLOT_WIDTH = 5.0
KEY_SLOT_DEPTH = 10.0
BLADE_LENGTH = 40.0
BLADE_WIDTH = 12.0
BLADE_THICKNESS = 4.0
BLADE_COUNT = 3
CHAMFER_SIZE = 1.0
BLADE_OVERLAP = 2.0

hub = s3d.cylinder("PropellerHub", HUB_RADIUS * 2, HUB_LENGTH)
s3d.pocket(hub, s3d.rect(KEY_SLOT_WIDTH, KEY_SLOT_DEPTH), depth=HUB_RADIUS, on=s3d.Frame((0, -HUB_RADIUS, HUB_LENGTH / 2), normal=(0, -1, 0), up=(0, 0, 1)))
blade_profile = s3d.poly([(HUB_RADIUS - BLADE_OVERLAP, 0), (HUB_RADIUS + BLADE_LENGTH, BLADE_WIDTH / 2), (HUB_RADIUS + BLADE_LENGTH, -BLADE_WIDTH / 2)])
blade = s3d.extrude("blade", blade_profile, BLADE_THICKNESS)
blade = s3d.at(blade, z=(HUB_LENGTH - BLADE_THICKNESS) / 2)
blades = s3d.at(blade, on=s3d.ring(BLADE_COUNT, 0))
s3d.join(hub, blades)
s3d.chamfer(hub, CHAMFER_SIZE, edges="top")