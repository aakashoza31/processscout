import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
HEIGHT = 25.0
WALL_THICK = 4.0
CAV_WIDTH = 50.0
CAV_DEPTH = 40.0
CAV_HEIGHT = 15.0
CYL_DIA = 12.0
CYL_HEIGHT = 18.0
TOP_FILLET = 2.0
EDGE_CHAMFER = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_OFFSET = 10.0
RIB_THICK = 3.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 5.0
RIB_OFFSET = 2.0

body = s3d.at(s3d.box("Mount socket", WIDTH, DEPTH, HEIGHT), y=DEPTH / 2 - RIB_LENGTH / 2 + RIB_OFFSET)
s3d.fillet(body, TOP_FILLET, edges="side")
s3d.chamfer(body, EDGE_CHAMFER, edges="top bottom")
outer = s3d.at(s3d.box("Cavity outer cutter", CAV_WIDTH, CAV_DEPTH, CAV_HEIGHT + 2 * EDGE_CHAMFER), z=-EDGE_CHAMFER, y=DEPTH / 2 - RIB_LENGTH / 2 + RIB_OFFSET)
inner = s3d.at(s3d.box("Cavity inner plug", CAV_WIDTH - 2 * WALL_THICK, CAV_DEPTH - 2 * WALL_THICK, CAV_HEIGHT + 2 * EDGE_CHAMFER), z=-EDGE_CHAMFER, y=DEPTH / 2 - RIB_LENGTH / 2 + RIB_OFFSET)
s3d.cut(outer, inner)
s3d.cut(body, outer)
boss = s3d.cylinder("Central cylinder", CYL_DIA, CYL_HEIGHT)
s3d.join(body, s3d.at(boss, y=DEPTH / 2 - RIB_LENGTH / 2 + RIB_OFFSET))
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, WIDTH - 2 * MOUNT_OFFSET, DEPTH - 2 * MOUNT_OFFSET).move(y=DEPTH / 2 - RIB_LENGTH / 2 + RIB_OFFSET))
rib = s3d.box("Rib", RIB_THICK, RIB_LENGTH, RIB_HEIGHT)
s3d.join(body, s3d.at(rib, x=-WIDTH / 2 + RIB_OFFSET, y=-DEPTH / 2 + RIB_OFFSET + DEPTH / 2 - RIB_LENGTH / 2 + RIB_OFFSET))