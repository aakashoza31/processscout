import sand3d as s3d

GEAR_DIAMETER = 60.0
GEAR_THICKNESS = 10.0
MOUNT_WIDTH = 80.0
MOUNT_DEPTH = 50.0
MOUNT_THICKNESS = 12.0
LOFT_HEIGHT = GEAR_THICKNESS
CHAMFER_SIZE = 1.0
THREAD_DIAMETER = 8.0
THREAD_LENGTH = 15.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 8.0
RIB_SPACING = 20.0

housing = s3d.loft("GearHousing", s3d.at(s3d.circle(GEAR_DIAMETER), z=0), s3d.at(s3d.rect(MOUNT_WIDTH, MOUNT_DEPTH), z=LOFT_HEIGHT))
ribs = s3d.at(s3d.box("Ribs", RIB_THICKNESS, MOUNT_DEPTH - 2 * RIB_SPACING, RIB_HEIGHT), on=s3d.grid(2, 1, RIB_SPACING * 2), z=LOFT_HEIGHT)
housing = s3d.join(housing, ribs)
s3d.hole(housing, THREAD_DIAMETER, depth=None)
s3d.chamfer(housing, CHAMFER_SIZE, edges="side", angle=30)