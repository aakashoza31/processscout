import sand3d as s3d
ROOT_RADIUS = 76.2
TOOTH_RADIUS = 84.58
TOOTH_COUNT = 24
BODY_DEPTH = 50.8
EDGE_ROUND = 6.35
BOSS_BASE_RADIUS = 17.4625
BOSS_BASE_DEPTH = 6.35
BOSS_NECK_RADIUS = 14.2875
BOSS_NECK_DEPTH = 12.7
BOSS_TOP_RADIUS = 17.4625
BOSS_TOP_DEPTH = 6.35
BORE_RADIUS = 6.35
body = s3d.cylinder("Lobed body", 2 * ROOT_RADIUS, BODY_DEPTH)
lobes = s3d.at(s3d.cylinder("Lobes", 2 * (TOOTH_RADIUS - ROOT_RADIUS), BODY_DEPTH), on=s3d.ring(TOOTH_COUNT, ROOT_RADIUS))
s3d.join(body, lobes)
s3d.fillet(body, EDGE_ROUND, edges="top bottom")
base = s3d.at(s3d.cylinder("Boss base", 2 * BOSS_BASE_RADIUS, BOSS_BASE_DEPTH), z=BODY_DEPTH)
neck = s3d.at(s3d.cylinder("Boss neck", 2 * BOSS_NECK_RADIUS, BOSS_NECK_DEPTH), z=BODY_DEPTH + BOSS_BASE_DEPTH)
top = s3d.at(s3d.cylinder("Boss top", 2 * BOSS_TOP_RADIUS, BOSS_TOP_DEPTH), z=BODY_DEPTH + BOSS_BASE_DEPTH + BOSS_NECK_DEPTH)
s3d.join(body, base, neck, top)
s3d.hole(body, 2 * BORE_RADIUS)