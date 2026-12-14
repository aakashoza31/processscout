import sand3d as s3d

TOTAL_HEIGHT = 80.0
BASE_RADIUS = 30.0
WALL_THICKNESS = 3.0
TOP_RADIUS = 25.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 20.0
BOSS_OFFSET = BASE_RADIUS - BOSS_RADIUS + 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = TOP_RADIUS - WALL_THICKNESS - 4.0
CHAMFER_SIZE = 1.0

outer = s3d.loft("Outer shell", s3d.at(s3d.circle(BASE_RADIUS * 2.0), z=0), s3d.at(s3d.polygon(6, TOP_RADIUS * 2.0), z=TOTAL_HEIGHT))
inner = s3d.loft("Inner shell", s3d.at(s3d.circle((BASE_RADIUS - WALL_THICKNESS) * 2.0), z=0), s3d.at(s3d.polygon(6, (TOP_RADIUS - WALL_THICKNESS) * 2.0), z=TOTAL_HEIGHT))
s3d.cut(outer, inner)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2.0, BOSS_HEIGHT), x=BOSS_OFFSET, z=0)
s3d.join(outer, boss)
s3d.chamfer(outer, CHAMFER_SIZE, edges="top", angle=30)
s3d.hole(outer, MOUNT_HOLE_DIAMETER, depth=TOTAL_HEIGHT + BOSS_HEIGHT + WALL_THICKNESS, on=s3d.ring(6, MOUNT_HOLE_OFFSET, start=0))