import sand3d as s3d

LEVER_LENGTH = 80.0
LEVER_WIDTH = 20.0
LEVER_THICKNESS = 8.0
PIVOT_RADIUS = 10.0
CUTOUT_WIDTH = 6.0
CUTOUT_HEIGHT = LEVER_THICKNESS - 2.0
CUTOUT_SPACING = 12.0
CUTOUT_COUNT = 5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 15.0
CHAMFER_SIZE = 0.8
RIB_HEIGHT = 3.0
RIB_THICKNESS = 3.0
RIB_SPACING = 20.0
CUTTER_EXTRA = 2.0

lever = s3d.at(s3d.box("lever", LEVER_LENGTH, LEVER_WIDTH, LEVER_THICKNESS), z=10)
pivot = s3d.at(s3d.cylinder("pivot", PIVOT_RADIUS * 2, LEVER_THICKNESS), x=-LEVER_LENGTH / 2 + PIVOT_RADIUS, z=10, rx=90)
s3d.join(lever, pivot)
s3d.chamfer(lever, CHAMFER_SIZE, edges="side")
cutouts = s3d.at(s3d.extrude("cutout", s3d.rect(CUTOUT_WIDTH, CUTOUT_HEIGHT), LEVER_THICKNESS + CUTTER_EXTRA), on=s3d.grid(CUTOUT_COUNT, 1, CUTOUT_SPACING).move(x=-LEVER_LENGTH / 2 + CUTOUT_SPACING / 2), z=9)
s3d.cut(lever, cutouts)
hole_face = s3d.Frame((0, LEVER_WIDTH / 2, 14), normal=(0, 1, 0), up=(0, 0, 1))
hole_frames = s3d.grid(2, 1, LEVER_LENGTH - 2 * MOUNT_HOLE_OFFSET, on=hole_face)
s3d.hole(lever, MOUNT_HOLE_DIAMETER, depth=LEVER_WIDTH + CUTTER_EXTRA, on=hole_frames)
rib_rows = int(LEVER_LENGTH / RIB_SPACING) + 1
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), on=s3d.grid(rib_rows, 1, RIB_SPACING), z=10)
s3d.join(lever, ribs)