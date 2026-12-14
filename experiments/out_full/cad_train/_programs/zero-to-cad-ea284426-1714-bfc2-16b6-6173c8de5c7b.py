import sand3d as s3d

WIDTH = 80.0
DEPTH = 20.0
HEIGHT = 10.0
SPLIT_WIDTH = 4.0
SPLIT_GAP = 2.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIM_HEIGHT = 3.0
RIM_EXTENSION = 5.0
CHAMFER = 1.0
HOLE_DIA = 4.0
CBORE_DIA = 6.5
CBORE_DEPTH = 3.0

base = s3d.at(s3d.box("Lid stop", WIDTH, DEPTH, HEIGHT), y=-RIM_EXTENSION / 2)
s3d.chamfer(base, CHAMFER, edges="top")
s3d.cut(base, s3d.at(s3d.box("Split cutter", SPLIT_WIDTH, DEPTH + 2.0, HEIGHT + 2.0), y=-RIM_EXTENSION / 2, z=-1.0))
rib_x = WIDTH / 2 - RIM_EXTENSION - RIB_THICKNESS / 2
rib_y = DEPTH / 2 - RIB_THICKNESS / 2 - RIM_EXTENSION / 2
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIM_EXTENSION, RIB_HEIGHT), x=-rib_x, y=rib_y, z=0)
ribs = [ribs, s3d.at(s3d.box("Rib", RIB_THICKNESS, RIM_EXTENSION, RIB_HEIGHT), x=rib_x, y=rib_y, z=0)]
s3d.join(base, ribs)
rim = s3d.at(s3d.box("Front rim", WIDTH - 2 * RIM_EXTENSION, RIM_EXTENSION, RIM_HEIGHT), y=DEPTH / 2 + RIM_EXTENSION / 2 - RIM_EXTENSION / 2, z=0)
s3d.join(base, rim)
s3d.hole(base, HOLE_DIA, on=[s3d.Frame((-WIDTH / 4, -DEPTH / 2 - RIM_EXTENSION / 2, HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)), s3d.Frame((WIDTH / 4, -DEPTH / 2 - RIM_EXTENSION / 2, HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1))], cbore=(CBORE_DIA, CBORE_DEPTH))