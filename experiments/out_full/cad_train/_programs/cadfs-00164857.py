import sand3d as s3d
OUTER_WIDTH = 25.4
INNER_WIDTH = 22.225
WALL = (OUTER_WIDTH - INNER_WIDTH) / 2
LENGTH = 210.09
SMALL_HOLE_RADIUS = 2.15
LARGE_HOLE_RADIUS = 4.7625
HOLE_Z_LOW = 3.97
HOLE_Z_MID_LOW = 67.47
HOLE_Z_MID_HIGH = 142.62
HOLE_Z_HIGH = 206.12
END_SLOT_HEIGHT = 3.97
CUT_CLEARANCE = 0.2
CUT_DEPTH = WALL + 2 * CUT_CLEARANCE
outer = s3d.box("Parametric square tube", OUTER_WIDTH, OUTER_WIDTH, LENGTH)
inner = s3d.box("Interior", INNER_WIDTH, INNER_WIDTH, LENGTH + 2 * CUT_CLEARANCE)
s3d.cut(outer, s3d.at(inner, z=-CUT_CLEARANCE))
neg_frames = [s3d.Frame((0, -OUTER_WIDTH / 2, z), normal=(0, 1, 0), up=(0, 0, 1)) for z in (HOLE_Z_LOW, HOLE_Z_MID_LOW, HOLE_Z_MID_HIGH, HOLE_Z_HIGH)]
s3d.hole(outer, 2 * SMALL_HOLE_RADIUS, on=neg_frames, depth=CUT_DEPTH)
pos_frames = [s3d.Frame((0, OUTER_WIDTH / 2, z), normal=(0, -1, 0), up=(0, 0, 1)) for z in (HOLE_Z_MID_LOW, HOLE_Z_MID_HIGH)]
s3d.hole(outer, 2 * LARGE_HOLE_RADIUS, on=pos_frames, depth=CUT_DEPTH)
# Rounded end openings are represented by round bores at the source circle centres.
end_frames = [s3d.Frame((0, OUTER_WIDTH / 2, z), normal=(0, -1, 0), up=(0, 0, 1)) for z in (END_SLOT_HEIGHT, LENGTH - END_SLOT_HEIGHT)]
s3d.hole(outer, 2 * LARGE_HOLE_RADIUS, on=end_frames, depth=CUT_DEPTH)
