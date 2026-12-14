import sand3d as s3d
OUTER_DIAMETER = 40.0
WALL_THICKNESS = 4.0
CLIP_LENGTH = 70.0
SPRING_SLOT_WIDTH = 8.0
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 4.0
CHAMFER_DISTANCE = 0.5
TAB_HEIGHT = 12.0

outer_radius = OUTER_DIAMETER / 2.0
inner_radius = outer_radius - WALL_THICKNESS
cutter_extra_depth = WALL_THICKNESS / 2.0
clip = s3d.tube("clip", OUTER_DIAMETER, inner_radius * 2, CLIP_LENGTH)
tab = s3d.at(s3d.box("tab", WALL_THICKNESS, TAB_HEIGHT, CLIP_LENGTH), x=outer_radius)
s3d.join(clip, tab)
slot = s3d.at(s3d.box("spring slot", WALL_THICKNESS + cutter_extra_depth, SPRING_SLOT_WIDTH, CLIP_LENGTH + cutter_extra_depth), x=outer_radius)
s3d.cut(clip, slot)
s3d.chamfer(clip, CHAMFER_DISTANCE, angle=30)