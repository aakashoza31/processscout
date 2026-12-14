import sand3d as s3d

INNER_WIDTH = 12.7
STEP_HEIGHT = 6.35
OUTER_WIDTH = 25.4
TOTAL_WIDTH = 38.1
TOTAL_HEIGHT = 31.75
DEPTH = 25.4
GROOVE_START = 6.35
GROOVE_END = 19.05
GROOVE_BOTTOM = 25.4
GROOVE_TOP = TOTAL_HEIGHT

body = s3d.extrude("SteppedBody", s3d.poly([(0, 0), (INNER_WIDTH, 0), (INNER_WIDTH, STEP_HEIGHT), (OUTER_WIDTH, STEP_HEIGHT), (OUTER_WIDTH, 0), (TOTAL_WIDTH, 0), (TOTAL_WIDTH, TOTAL_HEIGHT), (0, TOTAL_HEIGHT)]), DEPTH)
s3d.transform(body, x=-TOTAL_WIDTH / 2, y=DEPTH / 2, rx=90)
groove_clearance = 1.0
groove = s3d.box("TopGrooveCutter", TOTAL_WIDTH + 2 * groove_clearance, GROOVE_END - GROOVE_START, GROOVE_TOP - GROOVE_BOTTOM + groove_clearance)
s3d.at(groove, x=0, y=(GROOVE_START + GROOVE_END) / 2 - DEPTH / 2, z=GROOVE_BOTTOM)
s3d.cut(body, groove)