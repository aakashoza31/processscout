import sand3d as s3d

PULLEY_DIAMETER = 80.0
HUB_DIAMETER = 30.0
HUB_WIDTH = 12.0
BELT_GROOVE_DEPTH = 5.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 8.0
RIB_COUNT = 6
RIB_WIDTH = 6.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 4.0
FILLET_RADIUS = 1.0
SHAFT_HOLE_DIAMETER = 10.0

hub_radius = HUB_DIAMETER / 2
outer_radius = PULLEY_DIAMETER / 2
groove_radius = outer_radius - BELT_GROOVE_DEPTH / 2
rib_radius = hub_radius * 0.6

pulley = s3d.cylinder("pulley", PULLEY_DIAMETER, HUB_WIDTH)
s3d.fillet(pulley, FILLET_RADIUS, edges="all")
keyway = s3d.at(s3d.box("keyway", KEYWAY_WIDTH, HUB_WIDTH + 2 * FILLET_RADIUS, KEYWAY_DEPTH), x=hub_radius - KEYWAY_DEPTH / 2)
s3d.cut(pulley, keyway)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, rib_radius), z=HUB_WIDTH)
s3d.join(pulley, ribs)
s3d.hole(pulley, SHAFT_HOLE_DIAMETER)
groove = s3d.at(s3d.cylinder("groove", 2 * groove_radius, BELT_GROOVE_DEPTH + RIB_HEIGHT + FILLET_RADIUS), z=HUB_WIDTH - BELT_GROOVE_DEPTH)
s3d.cut(pulley, groove)