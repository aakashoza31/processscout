import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_HEIGHT = 80.0
PLATE_THICKNESS = 5.0
OUTER_CHAMFER = 2.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 20.0
BOSS_SIZE = 30.0
BOSS_HEIGHT = 10.0
BOSS_FILLET = 5.0
SMALL_FILLET = 2.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
RIB_SPACING = 12.0
RIB_HEIGHT = 3.0
RIB_CHAMFER = 0.5
HOLE_DEPTH = PLATE_THICKNESS + BOSS_HEIGHT + RIB_HEIGHT + 2.0
plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=OUTER_CHAMFER), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_WIDTH-2*HOLE_OFFSET, PLATE_HEIGHT-2*HOLE_OFFSET), depth=HOLE_DEPTH)
boss = s3d.extrude("Boss", s3d.rect(BOSS_SIZE, BOSS_SIZE, r=BOSS_FILLET), BOSS_HEIGHT)
s3d.chamfer(boss, SMALL_FILLET, edges="all")
s3d.join(plate, boss)
xs = s3d.grid(5, 1, RIB_SPACING).move(x=-4, z=-RIB_HEIGHT)
ys = s3d.grid(1, 5, 0, RIB_SPACING).move(y=-4, z=-RIB_HEIGHT)
edge_x = s3d.at(s3d.box("Ribs X", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=xs.move(y=-28))
edge_x2 = s3d.at(s3d.box("Ribs X2", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=xs.move(y=20))
edge_y = s3d.at(s3d.box("Ribs Y", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=ys.move(x=-28))
edge_y2 = s3d.at(s3d.box("Ribs Y2", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=ys.move(x=20))
ribs = s3d.merge(edge_x, edge_x2, edge_y, edge_y2)
s3d.chamfer(ribs, RIB_CHAMFER, edges="all")
s3d.join(plate, ribs)