import sand3d as s3d

WIDTH = 80.0
DEPTH = 30.0
HEIGHT = 12.0
WALL = 3.0
KEY_WIDTH = 12.0
KEY_DEPTH = 8.0
KEY_OFFSET = 30.0
FILLET = 0.5
RIB_HEIGHT = 6.0
RIB_THICKNESS = 2.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 6.5
CBORE_DEPTH = 3.0
HOLE_X1 = 20.0
HOLE_X2 = 60.0

base = s3d.box("Base", WIDTH, DEPTH, HEIGHT)
key_cut_depth = DEPTH - WALL
key = s3d.at(s3d.box("Key cutter", KEY_WIDTH, key_cut_depth, KEY_DEPTH), x=KEY_OFFSET-WIDTH/2, y=DEPTH/2-key_cut_depth/2, z=(HEIGHT-KEY_DEPTH)/2)
s3d.cut(base, key)
s3d.hole(base, HOLE_DIAMETER, on=[s3d.Frame((HOLE_X1-WIDTH/2, 0, 0)), s3d.Frame((HOLE_X2-WIDTH/2, 0, 0))], cbore=(CBORE_DIAMETER, CBORE_DEPTH))
rib_length = DEPTH - 2*WALL
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, rib_length, RIB_HEIGHT), on=[s3d.Frame((-WIDTH/4, 0, HEIGHT-RIB_HEIGHT)), s3d.Frame((WIDTH/4, 0, HEIGHT-RIB_HEIGHT))])
s3d.join(base, ribs)
s3d.fillet(base, FILLET, edges="side")