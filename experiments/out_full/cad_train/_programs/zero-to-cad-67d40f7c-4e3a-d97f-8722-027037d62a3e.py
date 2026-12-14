import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 60.0
BASE_THICKNESS = 8.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_SPACING_X = 50.0
MOUNT_HOLE_SPACING_Y = 30.0
HUB_HEIGHT = 30.0
HUB_BASE_RADIUS = 20.0
HUB_TOP_RADIUS = 12.0
SENSOR_SLOT_WIDTH = 10.0
SENSOR_SLOT_HEIGHT = 20.0
SENSOR_SLOT_SPACING = 25.0
STUD_SHANK_DIA = 4.0
STUD_SHANK_HEIGHT = 12.0
STUD_HEAD_DIA = 8.0
STUD_HEAD_HEIGHT = 4.0
STUD_OFFSET_X = 30.0
STUD_OFFSET_Y = 20.0

base = s3d.at(s3d.box("base", BASE_WIDTH, BASE_HEIGHT, BASE_THICKNESS), z=STUD_HEAD_HEIGHT)
s3d.chamfer(base, CHAMFER_SIZE)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y, on=base.face("top")))
s3d.pocket(base, s3d.rect(SENSOR_SLOT_WIDTH, SENSOR_SLOT_HEIGHT), depth=BASE_THICKNESS, on=s3d.grid(3, 1, SENSOR_SLOT_SPACING, on=base.face("top")))
shanks = s3d.at(s3d.cylinder("stud shank", STUD_SHANK_DIA, STUD_SHANK_HEIGHT), on=s3d.grid(2, 2, 2 * STUD_OFFSET_X, 2 * STUD_OFFSET_Y), z=STUD_HEAD_HEIGHT)
heads = s3d.at(s3d.cylinder("stud head", STUD_HEAD_DIA, STUD_HEAD_HEIGHT), on=s3d.grid(2, 2, 2 * STUD_OFFSET_X, 2 * STUD_OFFSET_Y))
s3d.join(base, shanks, heads)
hub_cylinder_height = HUB_HEIGHT * 0.6
hub_taper_height = HUB_HEIGHT - hub_cylinder_height
hub = s3d.at(s3d.cylinder("hub lower", 2 * HUB_BASE_RADIUS, hub_cylinder_height), z=BASE_THICKNESS + STUD_HEAD_HEIGHT)
taper = s3d.at(s3d.cone("hub taper", 2 * HUB_BASE_RADIUS, hub_taper_height, d2=2 * HUB_TOP_RADIUS), z=BASE_THICKNESS + STUD_HEAD_HEIGHT + hub_cylinder_height)
s3d.join(base, hub, taper)