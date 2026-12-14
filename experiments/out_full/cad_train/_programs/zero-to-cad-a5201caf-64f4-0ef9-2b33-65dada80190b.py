import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 60.0
BASE_THICKNESS = 5.0
FRAME_INSET = 6.0
FRAME_THICKNESS = 2.0
FRAME_HEIGHT = 8.0
POCKET_MARGIN = 4.0
POCKET_DEPTH = 3.0
HOLE_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 8.0
CHAMFER_DISTANCE = 0.5
COUNTERBORE_DEPTH = 0.5

outer_w = BASE_WIDTH - 2 * FRAME_INSET
outer_l = BASE_LENGTH - 2 * FRAME_INSET
inner_w = outer_w - 2 * FRAME_THICKNESS
inner_l = outer_l - 2 * FRAME_THICKNESS
pocket_w = inner_w - 2 * POCKET_MARGIN
pocket_l = inner_l - 2 * POCKET_MARGIN
base = s3d.box("base", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
walls = s3d.at(s3d.box("frame walls", outer_w, FRAME_THICKNESS, FRAME_HEIGHT), y=outer_l / 2 - FRAME_THICKNESS / 2, z=BASE_THICKNESS)
back = s3d.at(s3d.copy(walls), y=-(outer_l / 2 - FRAME_THICKNESS / 2))
side = s3d.at(s3d.box("side walls", FRAME_THICKNESS, inner_l, FRAME_HEIGHT), x=-(outer_w / 2 - FRAME_THICKNESS / 2), z=BASE_THICKNESS)
other_side = s3d.at(s3d.copy(side), x=outer_w / 2 - FRAME_THICKNESS / 2)
s3d.join(base, walls, back, side, other_side)
s3d.pocket(base, s3d.rect(pocket_w, pocket_l), depth=POCKET_DEPTH, on=base.face("top"))
s3d.hole(base, HOLE_DIAMETER, on=[(outer_w / 2, outer_l / 2), (-outer_w / 2, outer_l / 2), (-outer_w / 2, -outer_l / 2), (outer_w / 2, -outer_l / 2)])
s3d.hole(base, HOLE_DIAMETER, cbore=(COUNTERSINK_DIAMETER, COUNTERBORE_DEPTH), on=[(outer_w / 2, outer_l / 2), (-outer_w / 2, outer_l / 2), (-outer_w / 2, -outer_l / 2), (outer_w / 2, -outer_l / 2)])
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)
