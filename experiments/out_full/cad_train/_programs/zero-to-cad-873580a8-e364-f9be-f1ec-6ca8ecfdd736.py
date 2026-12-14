import sand3d as s3d

HUB_RADIUS = 30.0
HUB_HEIGHT = 15.0
FLANGE_RADIUS = 45.0
FLANGE_THICKNESS = 10.0
NUM_TEETH = 20
TOOTH_WIDTH = 3.0
TOOTH_HEIGHT = 5.0
HEX_SIDE = 12.0
CHAMFER_DIST = 1.0

hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
flange = s3d.at(s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=HUB_HEIGHT)
s3d.join(hub, flange)
tooth = s3d.at(s3d.box("tooth", TOOTH_WIDTH, TOOTH_HEIGHT, FLANGE_THICKNESS), z=HUB_HEIGHT)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, FLANGE_RADIUS))
s3d.join(hub, teeth)
hex_cutter = s3d.at(s3d.extrude("hex cutter", s3d.polygon(6, HEX_SIDE), HUB_HEIGHT + FLANGE_THICKNESS), z=HUB_HEIGHT / 2)
s3d.cut(hub, hex_cutter)
s3d.chamfer(hub, CHAMFER_DIST, edges="top")