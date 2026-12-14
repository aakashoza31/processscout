import sand3d as s3d

WIDTH = 80.0
HEIGHT = 50.0
THICKNESS = 4.0
CORNER_RADIUS = 5.0
EDGE_CHAMFER = 1.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 6.0
MOUNTING_HOLE_DIAMETER = 3.5
CBORE_DIAMETER = 6.0
CBORE_DEPTH = 3.0
HOLE_OFFSET_Y = -20.0
HOLE_SPACING = 30.0
POCKET_MARGIN = 10.0
POCKET_DEPTH = 2.0

plate = s3d.extrude("Plate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")
notch = s3d.at(s3d.box("SideNotch", 10, 15, THICKNESS), x=WIDTH / 2 - 5, z=THICKNESS / 2)
s3d.cut(plate, notch)
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y), cbore=(CBORE_DIAMETER, CBORE_DEPTH))
s3d.pocket(plate, s3d.rect(WIDTH - POCKET_MARGIN, HEIGHT - POCKET_MARGIN), depth=POCKET_DEPTH, on=plate.face("bottom"))
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=THICKNESS)
s3d.join(plate, boss)