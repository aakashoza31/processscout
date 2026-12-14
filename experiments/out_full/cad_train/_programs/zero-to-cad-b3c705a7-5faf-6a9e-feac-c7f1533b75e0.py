import sand3d as s3d
WIDTH = 80
BACK_HEIGHT = 60
FRONT_DEPTH = 30
THICKNESS = 8
GUSSET_THICKNESS = 3
SLOT_MARGIN = 10
SLOT_HEIGHT = 12
SCREW_HOLE_DIA = 4.5
SCREW_HEAD_DIA = 8.6
SCREW_HEAD_ANGLE = 90
EDGE_CHAMFER = 0.7
BASE_LENGTH_Y = BACK_HEIGHT + FRONT_DEPTH
base = s3d.box("Leak detector bracket", WIDTH, BASE_LENGTH_Y, THICKNESS)
base = s3d.at(base, z=4)
gusset = s3d.box("gusset", GUSSET_THICKNESS, FRONT_DEPTH, THICKNESS)
gusset = s3d.at(gusset, x=WIDTH/2-GUSSET_THICKNESS/2, y=BACK_HEIGHT/2, z=0)
left_gusset = s3d.at(s3d.copy(gusset), x=-(WIDTH/2-GUSSET_THICKNESS/2))
s3d.join(base, gusset, left_gusset)
back_frame = s3d.Frame((0, -BASE_LENGTH_Y/2, 4), normal=(0,-1,0), up=(0,0,1))
hole_frames = s3d.grid(2, 1, WIDTH/2, on=back_frame)
s3d.hole(base, SCREW_HOLE_DIA, on=hole_frames, csk=(SCREW_HEAD_DIA, SCREW_HEAD_ANGLE))
s3d.chamfer(base, EDGE_CHAMFER, edges="top")