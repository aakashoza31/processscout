import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 5.0
BASE_CORNER_RADIUS = 3.0
PILOT_HOLE_DIA = 4.0
PILOT_HOLE_OFFSET_Y = 20.0
CLIP_WIDTH = 12.0
CLIP_THICKNESS = 4.0
LEG1_LEN = 40.0
LEG2_LEN = 30.0
BEND_RADIUS = 8.0
EYELET_DIA = 6.0
EYELET_SPACING = 20.0
EYELET_OFFSET_FROM_BEND = 10.0
CHAMFER_DIST = 2.0

shift_x = 0
base = s3d.at(s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=CHAMFER_DIST), BASE_THICKNESS), x=shift_x)
s3d.hole(base, PILOT_HOLE_DIA, on=(0, PILOT_HOLE_OFFSET_Y))
leg1 = s3d.at(s3d.extrude("Clip leg 1", s3d.rect(LEG1_LEN, CLIP_WIDTH), CLIP_THICKNESS), x=shift_x, z=BASE_THICKNESS)
leg2 = s3d.at(s3d.extrude("Clip leg 2", s3d.rect(LEG2_LEN, CLIP_WIDTH), CLIP_THICKNESS), x=LEG1_LEN + BEND_RADIUS + shift_x, y=BEND_RADIUS, rz=90, z=BASE_THICKNESS)
bend = s3d.at(s3d.extrude("Clip bend", s3d.circle(2 * BEND_RADIUS), CLIP_THICKNESS), x=LEG1_LEN + shift_x, z=BASE_THICKNESS)
s3d.join(leg1, leg2, bend)
s3d.hole(leg1, EYELET_DIA, on=[(LEG1_LEN - EYELET_OFFSET_FROM_BEND + shift_x, CLIP_WIDTH / 2), (LEG1_LEN - EYELET_OFFSET_FROM_BEND - EYELET_SPACING + shift_x, CLIP_WIDTH / 2)])
s3d.join(base, leg1)