import sand3d as s3d

L = 100.0
W = 70.0
H = 30.0
T = 5.0
OIL_DEPTH = 8.0
OIL_W = 50.0
OIL_L = 80.0
GROOVE_W = 2.0
GROOVE_D = T
HOLE_R = 2.0
HOLE_OFF = 15.0
CHAM = 1.0

solid = s3d.box("Solid", L, W, H)
inner = s3d.at(s3d.box("Inner cavity", L - 2 * T, W - 2 * T, H - 2 * T), z=T)
s3d.cut(solid, inner)
groove = s3d.at(s3d.box("Groove", GROOVE_D, GROOVE_W, H), x=L / 2 - GROOVE_D / 2)
s3d.cut(solid, groove)
sump = s3d.at(s3d.box("Sump", OIL_L, OIL_W, OIL_DEPTH), z=T - OIL_DEPTH)
s3d.cut(solid, sump)
frames = [s3d.Frame((-L / 2 + HOLE_OFF, -W / 2 + T / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)), s3d.Frame((-L / 2 + HOLE_OFF, W / 2 - T / 2, 0), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((L / 2 - HOLE_OFF, -W / 2 + T / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)), s3d.Frame((L / 2 - HOLE_OFF, W / 2 - T / 2, 0), normal=(0, 1, 0), up=(0, 0, 1))]
s3d.hole(solid, 2 * HOLE_R, on=frames)
s3d.chamfer(solid, CHAM, angle=45, edges="top")