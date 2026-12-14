import sand3d as s3d

BLADE_LENGTH = 80.0
BLADE_THICKNESS = 5.0
BLADE_WIDTH = 20.0
HUB_RADIUS = 15.0
HUB_LENGTH = 10.0
VENT_WIDTH = 8.0
VENT_DEPTH = 4.0
LEAD_EDGE_FILLET = 0.5
EDGE_CHAMFER = 0.5
TWIST_ANGLE = 30.0

hub = s3d.cylinder("Impeller", HUB_RADIUS * 2, HUB_LENGTH)
profile = s3d.rect(BLADE_THICKNESS, BLADE_WIDTH)
root = s3d.at(profile, x=HUB_LENGTH / 2, z=0)
tip = s3d.at(profile, x=HUB_LENGTH / 2, z=BLADE_LENGTH, rz=TWIST_ANGLE)
blade = s3d.loft("TwistedBlade", root, tip)
impeller = s3d.join(hub, blade)
vent = s3d.box("VentCutter", VENT_DEPTH, VENT_WIDTH, BLADE_THICKNESS * 1.2)
vent = s3d.at(vent, x=HUB_LENGTH + VENT_DEPTH / 2, z=-BLADE_THICKNESS * 0.1)
s3d.cut(impeller, vent)
s3d.chamfer(impeller, min(EDGE_CHAMFER, LEAD_EDGE_FILLET), angle=30)
