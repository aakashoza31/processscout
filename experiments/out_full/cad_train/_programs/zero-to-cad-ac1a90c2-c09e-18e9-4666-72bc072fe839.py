import sand3d as s3d

SPACER_WIDTH = 80.0
SPACER_DEPTH = 30.0
SPACER_THICKNESS = 8.0
SPACER_CORNER_RADIUS = 3.0
CLIP_HEIGHT = 12.0
CLIP_THICKNESS = 3.0
CLIP_PROFILE_RADIUS = 2.0
CLIP_FILLET = 0.5
CLIP_CHAMFER = 0.8
CLIP_NOTCH_WIDTH = 6.0
CLIP_NOTCH_DEPTH = 4.0
BOOLEAN_CLEARANCE = SPACER_THICKNESS + 2.0

base = s3d.extrude("base", s3d.rect(SPACER_WIDTH, SPACER_DEPTH, r=SPACER_CORNER_RADIUS), SPACER_THICKNESS)
clip_x = SPACER_WIDTH / 2 - CLIP_THICKNESS / 2
clip_profile = s3d.poly([(0, 0), (CLIP_THICKNESS, 0), s3d.arc(center=(CLIP_THICKNESS, CLIP_PROFILE_RADIUS), r=CLIP_PROFILE_RADIUS, start=-90, end=90), (0, CLIP_HEIGHT), s3d.arc(center=(-CLIP_PROFILE_RADIUS, CLIP_HEIGHT-CLIP_PROFILE_RADIUS), r=CLIP_PROFILE_RADIUS, start=90, end=270)])
clip_right = s3d.at(s3d.extrude("clip_right", clip_profile, CLIP_THICKNESS), x=clip_x, z=SPACER_THICKNESS/2)
clip_left = s3d.transform(s3d.copy(clip_right), mirror="x")
s3d.join(base, clip_right, clip_left)
notch = s3d.extrude("notch", s3d.rect(CLIP_NOTCH_WIDTH, CLIP_NOTCH_DEPTH), BOOLEAN_CLEARANCE)
notches = [s3d.at(s3d.copy(notch), x=x, z=-1.0) for x in (clip_x, -clip_x)]
s3d.cut(base, *notches)
s3d.delete(notch)
s3d.chamfer(base, CLIP_CHAMFER, edges="all", angle=30)