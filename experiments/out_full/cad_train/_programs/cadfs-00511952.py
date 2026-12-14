import sand3d as s3d
OUTER_RADIUS = 50.8
INNER_RADIUS = 42.418
HUB_RADIUS = 12.7
SPOKE_WIDTH = 10.16
BOSS_RADIUS = 5.09
PLATE_THICKNESS = 2.54
BOSS_HEIGHT = 12.7
BORE_RADIUS = 10.6934
BORE_DEPTH = 10.16

plate = s3d.tube("annulus", OUTER_RADIUS * 2, INNER_RADIUS * 2, PLATE_THICKNESS)
spoke = s3d.extrude("spoke", s3d.rect(INNER_RADIUS - HUB_RADIUS + 0.1, SPOKE_WIDTH), PLATE_THICKNESS)
spokes = s3d.at(spoke, on=s3d.ring(3, (HUB_RADIUS + INNER_RADIUS) / 2, start=90))
s3d.join(plate, spokes)
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
bosses = s3d.at(boss, on=s3d.ring(3, INNER_RADIUS, start=90))
hub = s3d.cylinder("hub", HUB_RADIUS * 2, BOSS_HEIGHT)
s3d.join(plate, bosses, hub)
s3d.hole(plate, BORE_RADIUS * 2, depth=BORE_DEPTH, on=(0, 0))