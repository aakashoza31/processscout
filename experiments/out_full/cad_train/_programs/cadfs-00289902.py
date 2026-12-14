import sand3d as s3d

WIDTH = 50.8
BASE_DEPTH = 44.45
LENGTH = 101.6
STEP_DEPTH = 11.43
STEP_HEIGHT = 12.7
HOLE_DIAMETER = 6.5278
RAIL_WIDTH = 25.4

part = s3d.box("Base", WIDTH, BASE_DEPTH, LENGTH)
rail = s3d.box("RaisedRail", RAIL_WIDTH, BASE_DEPTH - STEP_DEPTH, STEP_HEIGHT)
rail = s3d.at(rail, x=-WIDTH / 2 + RAIL_WIDTH / 2, y=-BASE_DEPTH / 2 + (BASE_DEPTH - STEP_DEPTH) / 2, z=LENGTH - STEP_HEIGHT)
s3d.join(part, rail)
hole_frames = [s3d.Frame((-WIDTH / 2 + RAIL_WIDTH / 2, -BASE_DEPTH / 2, 38.1), normal=(0, -1, 0), up=(0, 0, 1)), s3d.Frame((-WIDTH / 2 + RAIL_WIDTH / 2, -BASE_DEPTH / 2, 76.2), normal=(0, -1, 0), up=(0, 0, 1))]
s3d.hole(part, HOLE_DIAMETER, on=hole_frames)