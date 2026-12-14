import sand3d as s3d
OVERALL_DIAM = 100
FLANGE_THICK = 5
COVER_DIAM = 70
COVER_THICK = 3
RIB_WIDTH = 4
RIB_HEIGHT = FLANGE_THICK
HOLE_SIDE = 3
HOLE_SPACING = 6
HOLE_ROWS = 5
HOLE_COLS = 5
CHAMFER_DIST = 0.2
GROOVE_WIDTH = 2
GROOVE_DEPTH = 1
base = s3d.cylinder("Flange", OVERALL_DIAM, FLANGE_THICK)
rib = s3d.box("Rib", RIB_WIDTH, OVERALL_DIAM, RIB_HEIGHT)
rib_cross = s3d.at(s3d.copy(rib), rz=90)
s3d.join(base, rib, rib_cross)
groove_tool = s3d.tube("Groove", OVERALL_DIAM - 2 * RIB_WIDTH, OVERALL_DIAM - 2 * (RIB_WIDTH + GROOVE_WIDTH), GROOVE_DEPTH)
s3d.cut(base, s3d.at(groove_tool, z=FLANGE_THICK - GROOVE_DEPTH))
plate = s3d.at(s3d.cylinder("Vent plate", COVER_DIAM, COVER_THICK), z=FLANGE_THICK)
s3d.join(base, plate)
s3d.pocket(base, s3d.rect(HOLE_SIDE, HOLE_SIDE), depth=COVER_THICK, on=s3d.grid(HOLE_ROWS, HOLE_COLS, HOLE_SPACING, HOLE_SPACING).move(z=FLANGE_THICK + COVER_THICK))
s3d.chamfer(base, CHAMFER_DIST, edges="top", angle=30)