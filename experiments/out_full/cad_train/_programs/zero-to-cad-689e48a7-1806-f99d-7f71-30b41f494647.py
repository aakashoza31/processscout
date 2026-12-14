import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 10.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 4.0
RIB_CLEARANCE = 5.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_DIAMETER_LARGE = 8.0
HOLE_DIAMETER_SMALL = 4.0
STEP_DEPTH = 4.0
SMALL_DEPTH = 6.0
CHAMFER_DIST = 0.8
COUNTERSINK_DIAMETER = 9.0
COUNTERSINK_DEPTH = 2.5
MOUNT_HOLE_OFFSET = 10.0
MOUNT_HOLE_RADIUS = 5.0

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, BASE_WIDTH - 2 * RIB_CLEARANCE, RIB_HEIGHT), on=s3d.grid(2, 1, BASE_LENGTH - RIB_THICKNESS))
s3d.at(ribs, z=BASE_THICKNESS)
s3d.join(base, ribs)
mount_frames = s3d.grid(2, 2, BASE_LENGTH - 2 * MOUNT_HOLE_OFFSET, BASE_WIDTH - 2 * MOUNT_HOLE_OFFSET)
outer = s3d.cylinder("Mount outer", COUNTERSINK_DIAMETER * 2, COUNTERSINK_DEPTH)
inner = s3d.cylinder("Mount inner", MOUNT_HOLE_RADIUS * 2, COUNTERSINK_DEPTH)
s3d.cut(outer, inner)
outer = s3d.at(outer, on=mount_frames)
s3d.cut(base, outer)
underside = base.face("bottom")
hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=underside)
s3d.hole(base, HOLE_DIAMETER_SMALL * 2, on=hole_frames)
s3d.hole(base, HOLE_DIAMETER_LARGE * 2, on=hole_frames, depth=STEP_DEPTH)
s3d.chamfer(base, CHAMFER_DIST, edges="side")