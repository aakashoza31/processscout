import sand3d as s3d

GEAR_HEIGHT = 10.0
BASE_HEIGHT = 5.0
BASE_DIAMETER = 80.0
KEY_WIDTH = 6.0
KEY_DEPTH = 4.0
KEY_LENGTH = 30.0
CHAMFER_DIST = 1.0
R1 = 8.0
R2 = 2.0

base = s3d.cylinder("BaseCylinder", BASE_DIAMETER, BASE_HEIGHT)
hub = s3d.at(s3d.gear("GearProfile", 4, 2.5, GEAR_HEIGHT), z=BASE_HEIGHT)
part = s3d.join(base, hub)
keyway = s3d.extrude("Keyway", s3d.rect(KEY_WIDTH, KEY_DEPTH), BASE_HEIGHT + GEAR_HEIGHT + KEY_LENGTH)
part = s3d.cut(part, keyway)
s3d.chamfer(part, CHAMFER_DIST, edges="cut", angle=30)