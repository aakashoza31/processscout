import sand3d as s3d

HUB_RADIUS = 20.0
HUB_HEIGHT = 10.0
HOLE_RADIUS = 2.0
HOLE_COUNT = 4
HOLE_CIRCLE_RADIUS = HUB_RADIUS - 5.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 3.0
BLADE_ROOT_RADIUS = 20.0
BLADE_TIP_RADIUS = 45.0
BLADE_HEIGHT = 30.0
BLADE_THICKNESS_ROOT = 4.0
BLADE_THICKNESS_TIP = 2.5
EDGE_CHAMFER = 0.5
HUB_FILLET = 0.8
BLADE_COUNT = 20

hub = s3d.extrude("hub", s3d.circle(HUB_RADIUS * 2), HUB_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=HUB_HEIGHT)
s3d.join(hub, boss)
s3d.hole(hub, HOLE_RADIUS * 2, on=s3d.grid(HOLE_COUNT, 1, HOLE_CIRCLE_RADIUS), depth=HUB_HEIGHT + BOSS_HEIGHT)
s3d.fillet(hub, HUB_FILLET, edges="top")

def make_blade():
    root = s3d.at(s3d.rect(BLADE_THICKNESS_ROOT, BLADE_THICKNESS_ROOT), x=BLADE_ROOT_RADIUS, z=HUB_HEIGHT)
    tip = s3d.at(s3d.rect(BLADE_THICKNESS_TIP, BLADE_THICKNESS_TIP), x=BLADE_TIP_RADIUS, z=HUB_HEIGHT + BLADE_HEIGHT)
    blade = s3d.loft("blade", root, tip)
    return s3d.chamfer(blade, EDGE_CHAMFER)

blades = s3d.at(make_blade(), on=s3d.ring(BLADE_COUNT, 0))
s3d.join(hub, blades)