import sand3d as s3d

HOUSING_WIDTH = 80.0
HOUSING_HEIGHT = 50.0
HOUSING_THICKNESS = 10.0
BORE_DIAMETER = 30.0
PIN_DIAMETER = 8.0
PIN_HEIGHT = HOUSING_THICKNESS + 3.0
PIN_OFFSET_X = 25.0
PIN_OFFSET_Y = 15.0
WALL_THICKNESS = 5.0
RIB_WIDTH = 6.0
RIB_SPACING = 20.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING = 40.0
CHAMFER_DIST = 1.0

housing = s3d.box("Housing", HOUSING_WIDTH, HOUSING_HEIGHT, HOUSING_THICKNESS)
s3d.hole(housing, BORE_DIAMETER)
ribs = s3d.at(s3d.box("Internal rib", RIB_WIDTH, HOUSING_HEIGHT - 2 * WALL_THICKNESS, HOUSING_THICKNESS), on=s3d.grid(3, 1, RIB_SPACING).move(x=10))
s3d.join(housing, ribs)
pin_frames = [s3d.Frame((PIN_OFFSET_X, PIN_OFFSET_Y, HOUSING_THICKNESS)), s3d.Frame((-PIN_OFFSET_X, PIN_OFFSET_Y, HOUSING_THICKNESS)), s3d.Frame((-PIN_OFFSET_X, -PIN_OFFSET_Y, HOUSING_THICKNESS)), s3d.Frame((PIN_OFFSET_X, -PIN_OFFSET_Y, HOUSING_THICKNESS))]
pins = s3d.at(s3d.cylinder("Locating pin", PIN_DIAMETER, PIN_HEIGHT), on=pin_frames)
s3d.join(housing, pins)
hole_frames = [s3d.Frame((0, -MOUNT_HOLE_SPACING / 2, HOUSING_THICKNESS / 2), normal=(1, 0, 0)), s3d.Frame((0, MOUNT_HOLE_SPACING / 2, HOUSING_THICKNESS / 2), normal=(1, 0, 0))]
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=hole_frames)
pocket_profile = s3d.rect(HOUSING_WIDTH - 2 * WALL_THICKNESS, HOUSING_THICKNESS / 2)
pocket_frame = s3d.Frame((0, -HOUSING_HEIGHT / 2, HOUSING_THICKNESS / 2), normal=(0, -1, 0), up=(0, 0, 1))
s3d.pocket(housing, pocket_profile, depth=HOUSING_THICKNESS / 2, on=pocket_frame)
s3d.chamfer(housing, CHAMFER_DIST, angle=30)
