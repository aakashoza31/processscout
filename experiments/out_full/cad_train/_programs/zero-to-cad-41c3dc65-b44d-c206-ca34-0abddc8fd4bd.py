import sand3d as s3d

HEX_FLAT_TO_FLAT = 80
HEX_HEIGHT = 40
HEX_RADIUS = HEX_FLAT_TO_FLAT / (2 * 0.866)
SLOT_WIDTH = 12
SLOT_LENGTH = 30
COUNTERBORE_DIAMETER = 20
COUNTER_BORE_DEPTH = 8
THROUGH_HOLE_DIAMETER = 10
CHAMFER_SIZE = 2
MOUNT_HOLE_DIAMETER = 8
MOUNT_HOLE_OFFSET = 20
BOSS_RADIUS = 5
BOSS_HEIGHT = 5

base = s3d.at(s3d.extrude("Base", s3d.polygon(6, HEX_RADIUS), HEX_HEIGHT), rz=30)
s3d.hole(base, THROUGH_HOLE_DIAMETER)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=HEX_HEIGHT)
s3d.pocket(base, s3d.circle(COUNTERBORE_DIAMETER), depth=COUNTER_BORE_DEPTH + CHAMFER_SIZE, on=base.face("top"))
s3d.chamfer(base, CHAMFER_SIZE, angle=45)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), y=-15, z=HEX_HEIGHT)
s3d.join(base, boss)
mount_depth = HEX_HEIGHT + BOSS_HEIGHT + CHAMFER_SIZE
mount_tool = s3d.at(s3d.cylinder("Mount hole cutter", MOUNT_HOLE_DIAMETER, mount_depth), x=-mount_depth / 2, y=0, z=HEX_HEIGHT, ry=90)
s3d.cut(base, mount_tool)
