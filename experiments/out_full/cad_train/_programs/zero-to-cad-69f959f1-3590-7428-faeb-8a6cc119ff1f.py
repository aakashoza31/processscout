import sand3d as s3d
CLIP_LENGTH = 80.0
CLIP_WIDTH = 30.0
BASE_THICKNESS = 5.0
LIP_LENGTH = 20.0
LIP_THICKNESS = 8.0
HINGE_WIDTH = 2.0
HINGE_THICKNESS = 1.0
CHAMFER_DISTANCE = 1.0
ETCH_DEPTH = 0.5
ETCH_FONT_SIZE = 6.0
base = s3d.at(s3d.box("clip", CLIP_LENGTH, CLIP_WIDTH, BASE_THICKNESS), x=-LIP_LENGTH / 2)
lip = s3d.at(s3d.box("lip", LIP_LENGTH, LIP_THICKNESS, LIP_THICKNESS), x=CLIP_LENGTH / 2)
s3d.join(base, lip)
hinge_cut_depth = LIP_THICKNESS - HINGE_THICKNESS
cutter_extra = CHAMFER_DISTANCE * 2
hinge_center_x = CLIP_LENGTH / 2 + LIP_LENGTH - (LIP_LENGTH / 2 - HINGE_WIDTH / 2) - LIP_LENGTH / 2
cutter = s3d.at(s3d.box("hinge cutter", hinge_cut_depth + cutter_extra, HINGE_WIDTH, hinge_cut_depth), x=hinge_center_x - (hinge_cut_depth + cutter_extra) / 2, z=HINGE_THICKNESS / 2)
s3d.cut(base, cutter)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=45)