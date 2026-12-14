import sand3d as s3d

LENGTH = 80.0
HEIGHT = 30.0
BRACKET_THICKNESS = 8.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 10.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 8.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0
RIB_COUNT = 3

outer = s3d.box("Bracket", LENGTH + 2 * WALL_THICKNESS, HEIGHT + 2 * WALL_THICKNESS, BRACKET_THICKNESS + 2 * WALL_THICKNESS)
s3d.chamfer(outer, WALL_THICKNESS)
core = s3d.at(s3d.box("Core", LENGTH, HEIGHT, BRACKET_THICKNESS), z=WALL_THICKNESS)
s3d.chamfer(core, CHAMFER_SIZE)
s3d.cut(outer, core)
s3d.pocket(outer, s3d.rect(SLOT_WIDTH, SLOT_DEPTH), depth=BRACKET_THICKNESS + 2 * WALL_THICKNESS, on=outer.face("top"))
hole_frames = [s3d.Frame((0, 0, WALL_THICKNESS + BRACKET_THICKNESS / 2 - HEIGHT / 2 + HEIGHT / 3), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, 0, WALL_THICKNESS + BRACKET_THICKNESS / 2 - HEIGHT / 2 + 2 * HEIGHT / 3), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(outer, HOLE_DIAMETER, on=hole_frames)
s3d.hole(outer, HOLE_DIAMETER, on=[s3d.Frame((0, 0, WALL_THICKNESS + BRACKET_THICKNESS / 2 - HEIGHT / 2 + HEIGHT / 3), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, 0, WALL_THICKNESS + BRACKET_THICKNESS / 2 - HEIGHT / 2 + 2 * HEIGHT / 3), normal=(-1, 0, 0), up=(0, 0, 1))])
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING).move(y=HEIGHT / 2 - RIB_HEIGHT / 2), z=BRACKET_THICKNESS / 2 + WALL_THICKNESS / 2 + WALL_THICKNESS)
s3d.join(outer, ribs)