import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_LENGTH = 60.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 4.0
OIL_POCKET_WIDTH = 40.0
OIL_POCKET_LENGTH = 30.0
OIL_POCKET_DEPTH = 8.0
DRILL_HOLE_DIA = 6.0
CHAMFER_DIST = 1.0
TAPPED_HOLE_DIA = 8.0
TAPPED_HOLE_LEN = 20.0
HEAD_DIA = 12.0
HEAD_DEPTH = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_SPACING = 15.0
MOUNT_HOLE_DIA = 5.0
MOUNT_SPACING_X = 20.0
MOUNT_SPACING_Y = 15.0

base = s3d.box("Housing", OUTER_WIDTH, OUTER_LENGTH, OUTER_HEIGHT)
interior = s3d.box("Interior cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS)
interior = s3d.at(interior, z=WALL_THICKNESS)
base = s3d.cut(base, interior)
ribs = s3d.extrude("Exterior rib", s3d.rect(RIB_WIDTH, OUTER_LENGTH - 2 * WALL_THICKNESS), RIB_HEIGHT)
ribs = s3d.at(ribs, on=s3d.grid(5, 1, RIB_SPACING).move(x=-3), z=OUTER_HEIGHT - RIB_HEIGHT / 2)
base = s3d.join(base, ribs)
pocket = s3d.extrude("Oil pocket cutter", s3d.rect(OIL_POCKET_WIDTH, OIL_POCKET_LENGTH), OIL_POCKET_DEPTH)
pocket = s3d.at(pocket, z=OUTER_HEIGHT - OIL_POCKET_DEPTH)
base = s3d.cut(base, pocket)
s3d.hole(base, DRILL_HOLE_DIA, depth=WALL_THICKNESS + OIL_POCKET_DEPTH, on=s3d.Frame((OIL_POCKET_WIDTH / 4, 0, OUTER_HEIGHT - OIL_POCKET_DEPTH), normal=(0, 0, -1)))
s3d.hole(base, TAPPED_HOLE_DIA, depth=TAPPED_HOLE_LEN, cbore=(HEAD_DIA, HEAD_DEPTH + WALL_THICKNESS), on=s3d.Frame((-OUTER_WIDTH / 2, 0, OUTER_HEIGHT - WALL_THICKNESS - HEAD_DEPTH), normal=(-1, 0, 0)))
mount_frames = s3d.grid(2, 2, OUTER_WIDTH - 2 * MOUNT_SPACING_X, OUTER_LENGTH - 2 * MOUNT_SPACING_Y)
s3d.hole(base, MOUNT_HOLE_DIA, depth=OUTER_HEIGHT, on=mount_frames)
