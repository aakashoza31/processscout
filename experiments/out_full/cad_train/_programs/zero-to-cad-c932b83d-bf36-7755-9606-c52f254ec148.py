import sand3d as s3d
LENGTH = 80.0
WIDTH = 40.0
HEIGHT = 30.0
WALL_THICK = 2.0
DRAFT_ANGLE_DEG = 5.0
HOLE_DIA = 5.0
HOLE_OFFSET = 5.0
CHAMFER_DIST = WALL_THICK * 0.5
PX = LENGTH / 2 - HOLE_OFFSET - HOLE_DIA / 2
PY = WIDTH / 2 - HOLE_OFFSET - HOLE_DIA / 2
CAVITY_LENGTH = LENGTH - 2 * WALL_THICK
CAVITY_WIDTH = WIDTH - 2 * WALL_THICK
CAVITY_HEIGHT = HEIGHT - 2 * WALL_THICK

outer = s3d.extrude("Enclosure", s3d.rect(LENGTH, WIDTH, chamfer=CHAMFER_DIST), HEIGHT)
cavity = s3d.extrude("Cavity", s3d.rect(CAVITY_LENGTH, CAVITY_WIDTH, chamfer=CHAMFER_DIST), CAVITY_HEIGHT)
s3d.at(cavity, z=WALL_THICK)
s3d.cut(outer, cavity)
s3d.hole(outer, HOLE_DIA, on=[(-PX, -PY), (PX, -PY), (PX, PY), (-PX, PY)])