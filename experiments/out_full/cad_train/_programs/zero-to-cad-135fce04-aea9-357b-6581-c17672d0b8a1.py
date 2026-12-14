import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 40.0
BASE_THICKNESS = 8.0
BASE_CHAMFER = 2.0
CLIP_WIDTH = 25.0
CLIP_THICKNESS = 6.0
CLIP_HEIGHT = 30.0
CLIP_GAP = 10.0
CLIP_FILLET = 1.0
LOOP_SIDE = 16.0
LOOP_HOLE_RATIO = 0.6
LOOP_OFFSET_Y = 12.0
LOOP_CHAMFER = 2.0
COUNTERBORE_DIAMETER = 8.0
THROUGH_HOLE_DIAMETER = 4.0
COUNTERBORE_DEPTH = 4.0
COUNTERBORE_POS_X = 0.0
COUNTERBORE_POS_Y = -15.0

base = s3d.at(s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=BASE_CHAMFER), BASE_THICKNESS), y=-3)
leg_width = CLIP_GAP / 2
slot_width = CLIP_WIDTH - 2 * CLIP_GAP
clip_center_y = BASE_DEPTH / 2 + CLIP_THICKNESS / 2 - 3
left_leg = s3d.at(s3d.box("left leg", leg_width, CLIP_THICKNESS, CLIP_HEIGHT), x=-slot_width / 2 - leg_width / 2, y=clip_center_y)
right_leg = s3d.at(s3d.box("right leg", leg_width, CLIP_THICKNESS, CLIP_HEIGHT), x=slot_width / 2 + leg_width / 2, y=clip_center_y)
loop = s3d.at(s3d.extrude("loop", s3d.rect(LOOP_SIDE, LOOP_SIDE, chamfer=LOOP_CHAMFER), CLIP_WIDTH), y=LOOP_OFFSET_Y - 3, z=BASE_THICKNESS)
s3d.hole(loop, LOOP_SIDE * LOOP_HOLE_RATIO, on=(0, LOOP_OFFSET_Y - 3))
s3d.join(base, left_leg, right_leg, loop)
s3d.hole(base, THROUGH_HOLE_DIAMETER, on=(COUNTERBORE_POS_X, COUNTERBORE_POS_Y - 3), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))