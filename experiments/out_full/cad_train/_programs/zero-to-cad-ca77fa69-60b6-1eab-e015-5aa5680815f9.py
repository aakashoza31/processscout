import sand3d as s3d

BASE_WIDTH = 45.0
BASE_LENGTH = 25.0
BASE_THICKNESS = 6.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 6.0
WALL_THICKNESS = 1.0
THROUGH_HOLE_RADIUS = 5.0
CHAMFER_SIZE = 0.8
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0

rib_length = BASE_LENGTH - 2 * WALL_THICKNESS
body = s3d.box("Base", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.at(boss, z=BASE_THICKNESS - BOSS_HEIGHT)
body = s3d.join(body, boss)
rib_x = BASE_WIDTH / 2 - WALL_THICKNESS - RIB_WIDTH / 2
rib = s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT)
rib = s3d.at(rib, x=rib_x, y=-rib_length / 2, z=BASE_THICKNESS / 2 - RIB_HEIGHT / 2)
rib_other = s3d.transform(s3d.copy(rib), mirror="x")
body = s3d.join(body, rib, rib_other)
groove_width = BASE_WIDTH - 2 * WALL_THICKNESS
groove_depth = 0.5
groove_height = 2.0
groove = s3d.box("Identification groove", groove_width, groove_depth + BASE_THICKNESS + BOSS_HEIGHT, groove_height)
groove = s3d.at(groove, y=BASE_LENGTH / 2 - groove_depth / 2, z=BASE_THICKNESS - groove_height / 2)
body = s3d.cut(body, groove)
body = s3d.hole(body, 2 * THROUGH_HOLE_RADIUS, on=s3d.Frame(origin=(0, 0, BASE_THICKNESS / 2), normal=(0, 1, 0)))
body = s3d.chamfer(body, CHAMFER_SIZE, angle=45)
body = s3d.at(body, y=5.25)