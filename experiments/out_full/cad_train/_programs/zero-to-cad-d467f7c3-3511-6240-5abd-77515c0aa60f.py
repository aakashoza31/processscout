import sand3d as s3d

MAX_DIM = 100.0
HUB_RADIUS = 20.0
HUB_HEIGHT = 8.0
DISC_RADIUS = 45.0
DISC_THICKNESS = 5.0
RIM_WIDTH = 10.0
RIM_THICKNESS = 6.0
HOLE_DIAMETER = 12.0
HOLE_COUNT = 6
CHAMFER_SIZE = 1.0
RIB_WIDTH = 4.0

outer_radius = DISC_RADIUS + RIM_WIDTH
rib_length = outer_radius - HUB_RADIUS
hole_radius = HUB_RADIUS + rib_length / 2
cutter_depth = HUB_HEIGHT + DISC_THICKNESS + RIM_THICKNESS + 2.0

hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
s3d.chamfer(hub, CHAMFER_SIZE, edges="top bottom")
disc = s3d.cylinder("disc", DISC_RADIUS * 2, DISC_THICKNESS)
s3d.join(hub, disc)
rim = s3d.tube("rim", outer_radius * 2, DISC_RADIUS * 2, RIM_THICKNESS)
s3d.join(hub, rim)
ribs = s3d.at(s3d.box("rib", rib_length, RIB_WIDTH, DISC_THICKNESS), on=s3d.ring(HOLE_COUNT, HUB_RADIUS + rib_length / 2))
s3d.join(hub, ribs)
s3d.hole(hub, HOLE_DIAMETER, depth=cutter_depth, on=s3d.ring(HOLE_COUNT, hole_radius))