import sand3d as s3d

STRAP_LEG_LENGTH = 40.0
STRAP_LEG_WIDTH = 15.0
STRAP_THICKNESS = 6.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 4.0
CHAMFER_DISTANCE = 2.0
CHAMFER_ANGLE_DEG = 30.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0

base_length = STRAP_LEG_LENGTH * 2
vertical = s3d.box("vertical_body", STRAP_LEG_WIDTH, base_length, STRAP_THICKNESS)
s3d.chamfer(vertical, CHAMFER_DISTANCE)
horizontal = s3d.box("horizontal_body", base_length, STRAP_LEG_WIDTH, STRAP_THICKNESS)
s3d.chamfer(horizontal, CHAMFER_DISTANCE)
body = s3d.join(vertical, horizontal)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, STRAP_LEG_WIDTH, RIB_HEIGHT), on=s3d.grid(7, 1, RIB_SPACING), z=STRAP_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=STRAP_THICKNESS)
s3d.join(body, ribs, boss)