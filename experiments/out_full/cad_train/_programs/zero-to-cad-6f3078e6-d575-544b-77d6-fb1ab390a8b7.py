import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 80.0
PLATE_THICKNESS = 8.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 10.0
BOSS_SIDE = 15.0
BOSS_HEIGHT = 10.0
BOSS_CHAMFER = 1.0
BLIND_HOLE_DIA = 4.0
BLIND_HOLE_DEPTH = 5.0
EDGE_MARGIN = 5.0
NUM_SPIRAL_HOLES = 30
SPIRAL_START_RADIUS = 5.0
SPIRAL_SPACING = 3.0
RIB_WIDTH = 8.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 3.0
RIB_SPACING_X = 20.0
RIB_SPACING_Y = 20.0
ANGLE_STEP = 0.8
POLYGON_SIDES = 6

plate = s3d.at(s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS), z=RIB_HEIGHT / 2)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET, PLATE_HEIGHT - 2 * MOUNT_HOLE_OFFSET))
boss = s3d.at(s3d.extrude("boss", s3d.polygon(POLYGON_SIDES, BOSS_SIDE), BOSS_HEIGHT), z=RIB_HEIGHT / 2)
s3d.chamfer(boss, BOSS_CHAMFER, edges="side")
rib_frames = [s3d.Frame((-20, -20, 0)), s3d.Frame((0, -20, 0)), s3d.Frame((20, -20, 0)), s3d.Frame((-20, 0, 0)), s3d.Frame((20, 0, 0)), s3d.Frame((-20, 20, 0)), s3d.Frame((0, 20, 0)), s3d.Frame((20, 20, 0))]
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=rib_frames, z=RIB_HEIGHT)
s3d.join(plate, boss, ribs)
