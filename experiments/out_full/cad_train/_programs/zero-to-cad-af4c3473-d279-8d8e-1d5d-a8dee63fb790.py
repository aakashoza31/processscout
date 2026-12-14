import sand3d as s3d

GUSSET_LENGTH = 80
GUSSET_WIDTH = 60
THICKNESS_PLATE = 8
BOSS_HEIGHT = 12
BOSS_RADIUS = 10
PILOT_HOLE_DIAMETER = 2
PILOT_OFFSET = 15
MOUNT_HOLE_DIAMETER = 10
CHAMFER_SIZE = 1

plate = s3d.extrude("Base", s3d.poly([(-40, -40), (40, -40), (40, 20), (20, 20), (20, 40), (-40, 40)], chamfer=CHAMFER_SIZE), THICKNESS_PLATE)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=20, y=20)
s3d.join(plate, boss)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[(30, -10), (-10, 30)], depth=THICKNESS_PLATE + BOSS_HEIGHT + THICKNESS_PLATE)