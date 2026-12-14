import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
TOP_LENGTH = 70.0
TOP_WIDTH = 50.0
HEIGHT = 40.0
LOFT_STEPS = 5
DIP_BOTTOM = 8.0
DIP_TOP = 4.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 30.0
SLOT_OFFSET = 5.0
MOUNT_FILLET_RADIUS = 3.0

body = s3d.loft("LoftBody",
    s3d.at(s3d.poly([(-40,-30),(40,-30),(40,22),(0,30),(-40,22)]), z=0),
    s3d.at(s3d.poly([(-39,-29),(39,-29),(39,21.8),(0,29),(-39,21.8)]), z=HEIGHT / LOFT_STEPS),
    s3d.at(s3d.poly([(-38,-28),(38,-28),(38,21.6),(0,28),(-38,21.6)]), z=2 * HEIGHT / LOFT_STEPS),
    s3d.at(s3d.poly([(-37,-27),(37,-27),(37,21.4),(0,27),(-37,21.4)]), z=3 * HEIGHT / LOFT_STEPS),
    s3d.at(s3d.poly([(-36,-26),(36,-26),(36,21.2),(0,26),(-36,21.2)]), z=4 * HEIGHT / LOFT_STEPS),
    s3d.at(s3d.poly([(-35,-25),(35,-25),(35,21),(0,25),(-35,21)]), z=HEIGHT))
s3d.cut(body, s3d.at(s3d.box("SlotCutter", BASE_LENGTH + TOP_LENGTH, SLOT_WIDTH, SLOT_HEIGHT), y=SLOT_OFFSET, z=HEIGHT - SLOT_HEIGHT / 2))
s3d.fillet(body, MOUNT_FILLET_RADIUS, edges="end")