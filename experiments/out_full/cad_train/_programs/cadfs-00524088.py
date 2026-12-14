import sand3d as s3d
OUTER_HALF_WIDTH = 10.0
OUTER_RADIUS = 3.0
WALL_THICKNESS = 2.0
INNER_HALF_WIDTH = OUTER_HALF_WIDTH - WALL_THICKNESS
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
TUBE_LENGTH = 300.0
NOTCH_LENGTH = 20.0
NOTCH_DEPTH = WALL_THICKNESS + 2.0
CUT_CLEARANCE = 1.0
outer = s3d.extrude("outer", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH, r=OUTER_RADIUS), TUBE_LENGTH, both=True)
inner = s3d.extrude("inner", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH, r=INNER_RADIUS), TUBE_LENGTH, both=True)
tube = s3d.cut(outer, inner)
tube = s3d.transform(tube, ry=90, z=OUTER_HALF_WIDTH)
side_profile = s3d.poly([(-TUBE_LENGTH / 2 - CUT_CLEARANCE, OUTER_HALF_WIDTH), (-TUBE_LENGTH / 2 - CUT_CLEARANCE, -OUTER_HALF_WIDTH), (-TUBE_LENGTH / 2 + NOTCH_LENGTH, OUTER_HALF_WIDTH)])
side_tool = s3d.extrude("side relief", side_profile, NOTCH_DEPTH + 2 * CUT_CLEARANCE, both=True)
side_tool = s3d.transform(side_tool, rx=90, y=-OUTER_HALF_WIDTH + (NOTCH_DEPTH - 2 * CUT_CLEARANCE) / 2)
tube = s3d.cut(tube, side_tool)
top_profile = s3d.poly([(TUBE_LENGTH / 2 - NOTCH_LENGTH, -OUTER_HALF_WIDTH), (TUBE_LENGTH / 2 + CUT_CLEARANCE, OUTER_HALF_WIDTH), (TUBE_LENGTH / 2 + CUT_CLEARANCE, -OUTER_HALF_WIDTH)])
top_tool = s3d.extrude("top relief", top_profile, NOTCH_DEPTH + 2 * CUT_CLEARANCE, both=True)
top_tool = s3d.transform(top_tool, z=OUTER_HALF_WIDTH - (NOTCH_DEPTH - 2 * CUT_CLEARANCE) / 2)
tube = s3d.cut(tube, top_tool)