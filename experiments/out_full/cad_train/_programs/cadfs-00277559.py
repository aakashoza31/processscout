import sand3d as s3d

DISK_RADIUS = 25.4
DISK_DEPTH = 3.175
BOSS_RADIUS = 5.52
BOSS_DEPTH = 7.9375

base = s3d.cylinder("disk", 2 * DISK_RADIUS, DISK_DEPTH)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_DEPTH), z=DISK_DEPTH)
s3d.join(base, boss)