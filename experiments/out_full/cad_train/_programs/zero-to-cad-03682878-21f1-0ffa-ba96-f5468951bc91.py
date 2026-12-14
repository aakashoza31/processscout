import sand3d as s3d

OUTER_DIAMETER = 80
WALL_THICKNESS = 5
HEIGHT = 60
KEYWAY_WIDTH = 6
KEYWAY_DEPTH = 3
BOSS_DIAMETER = 30
BOSS_HEIGHT = WALL_THICKNESS
MOUNT_HOLE_DIAMETER = 8
MOUNT_HOLE_SPACING = 40

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
body = s3d.revolve("main_block", [(inner_radius, 0), (outer_radius, 0), (outer_radius, HEIGHT), (inner_radius - KEYWAY_WIDTH, HEIGHT), (inner_radius - KEYWAY_WIDTH, HEIGHT - KEYWAY_DEPTH), (inner_radius, HEIGHT - KEYWAY_DEPTH)])
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING).move(y=-5))
s3d.transform(body, y=-5)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), y=30, z=27.5, ry=90)
s3d.join(body, boss)