import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_DEPTH = 40.0
PLATE_HEIGHT = 6.0
EDGE_CLEARANCE = 5.0
CHAMFER = 0.6
FILLET = 0.8
LATTICE_SPACING = 8.0
LATTICE_HOLE_DIAMETER = 2.0
BOSS_OFFSET = 12.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 4.0
BOSS_HOLE_DIAMETER = 3.0
BOSS_HOLE_SPACING = 7.0
RIB_HEIGHT = 1.5
RIB_THICKNESS = 2.0
NOTCH_WIDTH = 6.0
NOTCH_DEPTH = PLATE_DEPTH - 2 * EDGE_CLEARANCE

plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_HEIGHT)
s3d.cut(plate,
    s3d.at(s3d.box("left notch", NOTCH_WIDTH, NOTCH_DEPTH, PLATE_HEIGHT / 2), x=-PLATE_WIDTH / 2 + NOTCH_WIDTH / 2, z=PLATE_HEIGHT / 2),
    s3d.at(s3d.box("right notch", NOTCH_WIDTH, NOTCH_DEPTH, PLATE_HEIGHT / 2), x=PLATE_WIDTH / 2 - NOTCH_WIDTH / 2, z=PLATE_HEIGHT / 2))
s3d.chamfer(plate, CHAMFER, edges="side")
s3d.fillet(plate, FILLET, edges="top")
s3d.hole(plate, LATTICE_HOLE_DIAMETER, on=s3d.grid(8, 4, LATTICE_SPACING, LATTICE_SPACING).move(x=-2, y=-3))
rib = s3d.at(s3d.box("rib", PLATE_WIDTH - 2 * EDGE_CLEARANCE, RIB_THICKNESS, RIB_HEIGHT), z=PLATE_HEIGHT/2)
s3d.join(plate, rib)
boss_y = PLATE_DEPTH / 2 - BOSS_OFFSET
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), y=boss_y)
s3d.hole(boss, BOSS_HOLE_DIAMETER, on=s3d.grid(2, 1, BOSS_HOLE_SPACING).move(y=boss_y))
s3d.join(plate, boss)