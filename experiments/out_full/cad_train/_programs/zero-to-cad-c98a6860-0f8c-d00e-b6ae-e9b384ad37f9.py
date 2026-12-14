import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 50.0
BASE_HEIGHT = 12.0
POCKET_WIDTH = 60.0
POCKET_DEPTH = 40.0
POCKET_RECESS = 6.0
HOLE_DIAMETER = 8.0
CHAMFER_SIZE = 0.8
GRID_SPACING = 20.0

base = s3d.box("WaterValveHolder", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
# Recess open at the -Y face; the cutter extends slightly beyond the face.
recess = s3d.box("front recess", POCKET_WIDTH, POCKET_RECESS + CHAMFER_SIZE, POCKET_DEPTH)
recess = s3d.at(recess, y=-BASE_DEPTH / 2 + POCKET_RECESS / 2, z=BASE_HEIGHT / 2)
s3d.cut(base, recess)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
front = s3d.Frame((0, -BASE_DEPTH / 2, BASE_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1))
hole_frames = s3d.grid(2, 2, GRID_SPACING, GRID_SPACING, on=front)
hole_frames = [*hole_frames, front]
s3d.hole(base, HOLE_DIAMETER, on=hole_frames)
