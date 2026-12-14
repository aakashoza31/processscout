import sand3d as s3d

FLANGE_SIZE = 80.0
FLANGE_THICKNESS = 10.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
GROOVE_BEVEL = 0.6
HOLE_DIAMETER = 5.5
HOLE_DEPTH = 8.0
HOLE_OFFSET = 15.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 4.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 2.0
RIB_SPACING = 10.0

plate = s3d.at(s3d.box("Flange", FLANGE_SIZE, FLANGE_SIZE, FLANGE_THICKNESS), x=-5, y=5, z=4)
boss = s3d.at(s3d.cylinder("Mounting boss", 2*BOSS_RADIUS, BOSS_HEIGHT), x=FLANGE_SIZE/2-5, y=-FLANGE_SIZE/2+5, z=0)
s3d.join(plate, boss)
outer = s3d.at(s3d.extrude("Groove outer", s3d.rect(FLANGE_SIZE, FLANGE_SIZE), GROOVE_DEPTH), x=-5, y=5, z=FLANGE_THICKNESS+2)
inner = s3d.at(s3d.extrude("Groove inner", s3d.rect(FLANGE_SIZE-2*GROOVE_WIDTH, FLANGE_SIZE-2*GROOVE_WIDTH), GROOVE_DEPTH+0.01), x=-5, y=5, z=FLANGE_THICKNESS+2)
s3d.cut(outer, inner)
s3d.cut(plate, outer)
s3d.chamfer(plate, GROOVE_BEVEL, angle=45)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(-30,30),(20,30),(-30,-20),(20,-20),(-5,5)])
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, FLANGE_SIZE-2*GROOVE_WIDTH), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(8, 1, RIB_SPACING), x=-5, y=5, z=FLANGE_THICKNESS+4)
s3d.join(plate, ribs)
