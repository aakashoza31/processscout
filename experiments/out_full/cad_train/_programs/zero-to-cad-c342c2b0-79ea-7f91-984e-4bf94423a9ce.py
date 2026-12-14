import sand3d as s3d

WIDTH = 80.0
HEIGHT = 100.0
THICKNESS = 5.0
WALL_THICKNESS = 4.0
BOSS_RADIUS = 20.0
BOSS_HEIGHT = 20.0
FILLET_RADIUS = 2.0
CENTRAL_HOLE_DIA = 6.0
MOUNT_HOLE_DIA = 4.0
MOUNT_OFFSET = 15.0

base_z = THICKNESS - 1.0
boss_x = WIDTH / 2 - WALL_THICKNESS - BOSS_RADIUS / 2 - 3.0
mount_x = WIDTH / 2 - MOUNT_OFFSET - 3.0
mount_y = HEIGHT / 2 - MOUNT_OFFSET

frame = s3d.at(s3d.extrude("Frame", s3d.rect(WIDTH, HEIGHT), THICKNESS), x=-3.0)
opening = s3d.at(s3d.extrude("Frame opening", s3d.rect(WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), THICKNESS + 2.0), z=-1.0, x=-3.0)
s3d.cut(frame, opening)
rib = s3d.at(s3d.box("Rib", WALL_THICKNESS, WIDTH / 2, THICKNESS), x=-WIDTH / 2 + WALL_THICKNESS / 2 - 3.0)
s3d.join(frame, rib)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=boss_x, z=base_z)
s3d.fillet(boss, FILLET_RADIUS, edges="top bottom")
s3d.join(frame, boss)
s3d.hole(frame, CENTRAL_HOLE_DIA, on=(boss_x, 0))