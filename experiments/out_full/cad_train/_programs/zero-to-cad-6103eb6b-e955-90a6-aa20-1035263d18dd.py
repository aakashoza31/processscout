import sand3d as s3d

LEG_LEN = 30.0
LEG_W = 10.0
TH = 4.0
HOLE_RADIUS = 2.0
HOLE_X = 15.0
HOLE_Y = 5.0
HOLE_START = -1.0
HOLE_EXTRA = 2.0

long = s3d.box("long", LEG_LEN, LEG_W, TH)
short = s3d.box("short", LEG_W, LEG_LEN, TH)
short = s3d.at(short, x=0, y=0, z=0)
s3d.join(long, short)
s3d.hole(long, HOLE_RADIUS * 2, on=(HOLE_X, HOLE_Y))