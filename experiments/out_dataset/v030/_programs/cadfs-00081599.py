import sand3d as s3d

STEP = 304.8
TIER_HEIGHT = 203.2
BODY_DEPTH = 254.0
POCKET_MARGIN = 25.4
POCKET_HEIGHT = 203.2
POCKET_DEPTH = 6.35
LIP_START_Z = 127.0
LIP_DEPTH = 101.6 - 6.11

profile = s3d.poly([(-1.5 * STEP, -304.8), (1.5 * STEP, -304.8), (1.5 * STEP, 3 * TIER_HEIGHT - 304.8), (0.5 * STEP, 3 * TIER_HEIGHT - 304.8), (0.5 * STEP, 2 * TIER_HEIGHT - 304.8), (-0.5 * STEP, 2 * TIER_HEIGHT - 304.8), (-0.5 * STEP, TIER_HEIGHT - 304.8), (-1.5 * STEP, TIER_HEIGHT - 304.8)])
body = s3d.extrude("SteppedBody", profile, BODY_DEPTH)

pocket = s3d.extrude("SidePocket", s3d.rect(STEP - 2 * POCKET_MARGIN, POCKET_HEIGHT), POCKET_DEPTH)
s3d.transform(pocket, x=STEP / 2, y=TIER_HEIGHT - 304.8 + POCKET_DEPTH / 2, z=BODY_DEPTH / 2, rx=90)
s3d.cut(body, pocket)

lip_outline = s3d.poly([(POCKET_MARGIN, TIER_HEIGHT - 6.35 - 304.8), (STEP - POCKET_MARGIN, TIER_HEIGHT - 6.35 - 304.8), (273.29, 208.28 - 304.8), (152.4, 212.12 - 304.8), (31.51, 208.28 - 304.8)])
lip = s3d.extrude("CurvedStrip", lip_outline, LIP_DEPTH)
s3d.at(lip, z=LIP_START_Z)
s3d.join(body, lip)