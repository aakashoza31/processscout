import sand3d as s3d

MODULE = 2.0
NUM_TEETH = 30
GEAR_THICKNESS = 10.0
ADDENDUM = MODULE
DEDENDUM = 1.25 * MODULE
PITCH_RADIUS = NUM_TEETH * MODULE / 2.0
OUTER_RADIUS = PITCH_RADIUS + ADDENDUM
ROOT_RADIUS = PITCH_RADIUS - DEDENDUM
OVERLAP = 0.2
INNER_TOOTH_RADIUS = ROOT_RADIUS - OVERLAP
TOOTH_WIDTH = MODULE * 2.0
BORE_DIAMETER = 20.0
COUNTERSINK_DIAMETER = 30.0
COUNTERSINK_DEPTH = 5.0
CHAMFER_SIZE = 1.0
CLIP_WIDTH = 12.0
CLIP_THICKNESS = 4.0
CLIP_HEIGHT = 8.0
CLIP_ANGLE_DEG = 30.0
TOOTH_EXTRA_HEIGHT = 2.0

gear = s3d.cylinder("gear", ROOT_RADIUS * 2, GEAR_THICKNESS)
s3d.chamfer(gear, CHAMFER_SIZE, edges="top bottom", angle=45)
tooth_profile = s3d.poly([(INNER_TOOTH_RADIUS, -TOOTH_WIDTH / 2), (OUTER_RADIUS, -TOOTH_WIDTH / 2), s3d.arc(center=(OUTER_RADIUS, 0), r=0.5, start=-90, end=90), (INNER_TOOTH_RADIUS, TOOTH_WIDTH / 2)])
tooth = s3d.extrude("tooth", tooth_profile, GEAR_THICKNESS + TOOTH_EXTRA_HEIGHT)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, 0))
s3d.join(gear, teeth)
s3d.hole(gear, BORE_DIAMETER, on=(0, 0))
sink = s3d.cone("countersink", BORE_DIAMETER, COUNTERSINK_DEPTH, d2=COUNTERSINK_DIAMETER)
sink = s3d.at(sink, z=GEAR_THICKNESS - COUNTERSINK_DEPTH)
s3d.cut(gear, sink)
clip_profile = s3d.rect(CLIP_WIDTH, CLIP_THICKNESS, r=CLIP_THICKNESS / 4)
clip = s3d.extrude("clip", clip_profile, CLIP_HEIGHT)
clip = s3d.at(clip, x=(OUTER_RADIUS + CLIP_THICKNESS / 2) * 0.866, y=(OUTER_RADIUS + CLIP_THICKNESS / 2) * 0.5, z=(GEAR_THICKNESS - CLIP_HEIGHT) / 2, rz=CLIP_ANGLE_DEG)
s3d.join(gear, clip)
s3d.transform(gear, x=-0.2, y=0)