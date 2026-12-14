import sand3d as s3d
BRACKET_LENGTH = 70
BRACKET_WIDTH = 30
BRACKET_THICKNESS = 5
MOUNT_HOLE_DIAMETER = 6
MOUNT_HOLE_SPACING = 40
FILLET_RADIUS = 1.5
CHAMFER_SIZE = 0.5
BOSS_DIAMETER = 12
BOSS_HEIGHT = 2
RIB_LENGTH = BRACKET_LENGTH - 20
RIB_WIDTH = 4
RIB_HEIGHT = 3
plate = s3d.box("base", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BRACKET_THICKNESS - BOSS_HEIGHT)
s3d.join(plate, boss)
ribs = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=BRACKET_THICKNESS - RIB_HEIGHT)
ribs = s3d.at(ribs, on=[s3d.Frame((0, BRACKET_WIDTH / 4, 0)), s3d.Frame((0, -BRACKET_WIDTH / 4, 0))])
s3d.join(plate, ribs)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")