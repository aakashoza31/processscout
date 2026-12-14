import sand3d as s3d

OUTER_DIAMETER = 558.8
INNER_DIAMETER = 406.4
HUB_DIAMETER = 395.732
HUB_DEPTH = 203.2
RIM_DEPTH = 228.6
BOSS_RADIUS = 63.5
BOSS_OFFSET = 114.3
BOSS_DEPTH = 50.8
CENTRAL_RADIUS = 25.4
FILLET_RADIUS = 12.7

rim = s3d.tube("Rim", OUTER_DIAMETER, INNER_DIAMETER, RIM_DEPTH)
s3d.soften(rim, FILLET_RADIUS, angle=30)

hub = s3d.extrude("Hub", s3d.circle(HUB_DIAMETER), HUB_DEPTH)
hub = s3d.at(hub, z=(RIM_DEPTH - HUB_DEPTH) / 2)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_DEPTH)
bosses = s3d.at(boss, on=s3d.ring(4, BOSS_OFFSET), z=(RIM_DEPTH - BOSS_DEPTH) / 2)
center = s3d.at(s3d.cylinder("Center", CENTRAL_RADIUS * 2, BOSS_DEPTH), z=(RIM_DEPTH - BOSS_DEPTH) / 2)
s3d.join(hub, bosses, center)
s3d.merge(rim, hub)