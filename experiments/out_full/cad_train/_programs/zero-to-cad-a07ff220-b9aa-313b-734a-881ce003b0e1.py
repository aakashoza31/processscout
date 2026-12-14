import sand3d as s3d
LEN_BRACKET = 80.0
HT_BRACKET = 50.0
LEG_W = 20.0
BEND_R = 10.0
THK = 8.0
WALL_THK = 2.0
HOLE_DIA = 5.0
HOLE_SPACING = 30.0
CHAMFER = 1.0
RIB_W = 2.0
RIB_H = 6.0
bracket = s3d.extrude("bracket", s3d.poly([(-15, -24.65), (5, -24.65), (5, -9.65), s3d.arc(center=(5, 0.35), r=BEND_R, start=-90, end=135), (-5, 15.35), (-15, 25.35)]), THK)
s3d.chamfer(bracket, CHAMFER, edges="side")
s3d.hole(bracket, HOLE_DIA, on=s3d.grid(1, 2, 0, 20).move(x=-5, y=0.35))
