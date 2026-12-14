import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 120
PANEL_THICKNESS = 5
RIB_WIDTH = 20
RIB_THICKNESS = 3
HOLE_DIAMETER = 10
HOLE_COUNT = 4
HOLE_SPACING = 25
EDGE_CHAMFER = 1
BOSS_RADIUS = 10
BOSS_OFFSET = 5

base = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, chamfer=EDGE_CHAMFER), PANEL_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, PANEL_THICKNESS), x=PANEL_WIDTH / 2 + BOSS_OFFSET, z=0)
s3d.join(base, boss)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, PANEL_HEIGHT - 20, chamfer=EDGE_CHAMFER), RIB_THICKNESS), z=PANEL_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING).move(y=-((HOLE_COUNT - 1) * HOLE_SPACING) / 2))