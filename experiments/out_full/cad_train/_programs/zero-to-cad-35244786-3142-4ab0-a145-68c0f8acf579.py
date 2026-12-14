import sand3d as s3d

HUB_RADIUS = 20.0
HUB_HEIGHT = 10.0
CENTRAL_HOLE_DIAMETER = 10.0
DISC_RADIUS = 30.0
DISC_THICKNESS = 4.0
TAB_RADIAL_LENGTH = 12.0
TAB_CIRCUMFERENTIAL_WIDTH = 6.0
TAB_THICKNESS = HUB_HEIGHT
FILLET_RADIUS = 2.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = DISC_RADIUS - HUB_RADIUS - 2.0
SLOT_DEPTH = DISC_THICKNESS

hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
s3d.fillet(hub, FILLET_RADIUS, edges="top")
s3d.hole(hub, CENTRAL_HOLE_DIAMETER, depth=HUB_HEIGHT - DISC_THICKNESS, on=(0, 0, HUB_HEIGHT))
disc = s3d.cylinder("disc", DISC_RADIUS * 2, DISC_THICKNESS)
s3d.join(disc, hub)
slot_center_radius = (HUB_RADIUS + DISC_RADIUS) / 2
slot = s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH + 1.0)
slot = s3d.at(slot, z=-0.5)
s3d.cut(disc, s3d.at(slot, on=s3d.ring(8, slot_center_radius)))