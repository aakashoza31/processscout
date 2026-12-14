import sand3d as s3d

HUB_RADIUS = 15.0
HUB_THICKNESS = 10.0
BLADE_HEIGHT = 40.0
BLADE_THICKNESS = 8.0
BLADE_DEPTH = 5.0
SWEEP_FORWARD = 10.0
ROOT_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 4.0
HOLE_PATTERN_COUNT = 6
HOLE_RADIUS = HUB_RADIUS * 0.6
POCKET_WIDTH = 12.0
POCKET_HEIGHT = 8.0
POCKET_DEPTH = 3.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 6.0
PENETRATION = 0.5

root_x = HUB_RADIUS - PENETRATION
blade_z = HUB_THICKNESS / 2 - BLADE_DEPTH / 2 - PENETRATION
blade_end_x = HUB_RADIUS + BLADE_HEIGHT
blade_arc_start_x = HUB_RADIUS + BLADE_HEIGHT * 0.9
blade_arc_mid_x = HUB_RADIUS + BLADE_HEIGHT + SWEEP_FORWARD
blade_profile = s3d.poly([
    (root_x, -BLADE_THICKNESS / 2),
    (blade_arc_start_x, -BLADE_THICKNESS / 2),
    s3d.arc(through=(blade_arc_mid_x, 0), to=(blade_end_x, BLADE_THICKNESS / 2)),
    (root_x, BLADE_THICKNESS / 2),
])
hub = s3d.at(s3d.cylinder("hub", HUB_RADIUS * 2, HUB_THICKNESS), z=0)
blade = s3d.extrude("blade", blade_profile, BLADE_DEPTH, on=s3d.Frame((0, 0, blade_z + HUB_THICKNESS / 2)))
rib_x = HUB_RADIUS - RIB_THICKNESS - PENETRATION
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), x=rib_x + RIB_THICKNESS / 2, z=HUB_THICKNESS / 2 - RIB_THICKNESS / 2)
s3d.join(hub, blade, rib)
pocket = s3d.at(s3d.box("pocket tool", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH), z=HUB_THICKNESS - POCKET_DEPTH)
s3d.cut(hub, pocket)
s3d.hole(hub, HOLE_DIAMETER, depth=HUB_THICKNESS + BLADE_DEPTH + 2 * PENETRATION, on=s3d.ring(HOLE_PATTERN_COUNT, HOLE_RADIUS))