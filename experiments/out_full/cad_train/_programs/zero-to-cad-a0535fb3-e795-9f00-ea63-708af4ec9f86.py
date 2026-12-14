import sand3d as s3d

BAR_WIDTH = 50.0
BAR_DEPTH = 20.0
BAR_THICKNESS = 6.0
SHOULDER_HEIGHT = 10.0
SHOULDER_EXTENSION = 15.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET_X = 15.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 12.0
POCKET_THICKNESS = 2.0
POCKET_DEPTH = 4.0
POCKET_SPACING = 20.0

shoulder_width = BAR_WIDTH + SHOULDER_EXTENSION
shoulder_depth = BAR_DEPTH + SHOULDER_EXTENSION
total_height = BAR_THICKNESS + SHOULDER_HEIGHT
cutter_clearance = FILLET_RADIUS + 1.0
pocket_count = int(BAR_WIDTH / POCKET_SPACING) + 1

base = s3d.box("result", BAR_WIDTH, BAR_DEPTH, BAR_THICKNESS)
shoulder = s3d.at(s3d.box("shoulder", shoulder_width, shoulder_depth, SHOULDER_HEIGHT), z=BAR_THICKNESS)
s3d.join(base, shoulder)
s3d.fillet(base, FILLET_RADIUS, edges="top")
s3d.hole(base, HOLE_DIAMETER, on=[(-HOLE_OFFSET_X, 0), (HOLE_OFFSET_X, 0)])
slot = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, total_height + 2 * cutter_clearance), y=BAR_DEPTH / 2 - SLOT_WIDTH / 2, z=-cutter_clearance)
s3d.cut(base, slot)
pockets = s3d.at(s3d.box("pocket", POCKET_THICKNESS, POCKET_THICKNESS, POCKET_DEPTH + cutter_clearance), on=s3d.grid(pocket_count, 1, POCKET_SPACING), z=total_height - POCKET_DEPTH - cutter_clearance)
s3d.cut(base, pockets)