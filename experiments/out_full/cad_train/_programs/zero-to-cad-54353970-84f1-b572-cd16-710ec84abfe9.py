import sand3d as s3d

WIDTH = 80.0
DEPTH = 40.0
HEIGHT = 12.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 10.0
HOLE_DIAMETER = 8.0
CHAMFER = 2.0

base = s3d.at(s3d.box("Base", WIDTH, DEPTH, HEIGHT), z=4)
s3d.chamfer(base, CHAMFER, edges="side", angle=45)
s3d.hole(base, HOLE_DIAMETER)
rib_depth = DEPTH - 2 * CHAMFER
rib_pitch = RIB_WIDTH + RIB_SPACING
rib_count = int((WIDTH - 2 * CHAMFER + RIB_SPACING) // rib_pitch)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_depth, RIB_HEIGHT), on=s3d.grid(rib_count, 1, rib_pitch).move(x=-3), z=0)
s3d.join(base, ribs)