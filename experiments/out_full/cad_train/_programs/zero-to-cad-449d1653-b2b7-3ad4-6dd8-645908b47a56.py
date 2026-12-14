import sand3d as s3d

OUTER_DIAMETER = 80
HUB_DIAMETER = 40
PULLEY_WIDTH = 12
GROOVE_WIDTH = 4
GROOVE_DEPTH = 5
TOOTH_WIDTH = 6
TAP_DIAMETER = 6
RIB_THICKNESS = 4

outer_radius = OUTER_DIAMETER / 2
hub_radius = HUB_DIAMETER / 2
rib_length = outer_radius - hub_radius - 2

base = s3d.cone("Pulley", HUB_DIAMETER, PULLEY_WIDTH, d2=OUTER_DIAMETER)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, rib_length, PULLEY_WIDTH), x=hub_radius + RIB_THICKNESS / 2, y=rib_length / 2, on=s3d.ring(4, 0))
s3d.join(base, ribs)
s3d.hole(base, TAP_DIAMETER)