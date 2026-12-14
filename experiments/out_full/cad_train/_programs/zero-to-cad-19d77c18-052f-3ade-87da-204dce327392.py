import sand3d as s3d

PLATE_LENGTH = 100
PLATE_WIDTH = 80
PLATE_THICKNESS = 5
RIB_WIDTH = 15
RIB_THICKNESS = 5
RIB_HEIGHT = 8
HOLE_DIAMETER = 6
HOLE_SPACING = 20
EDGE_CLEARANCE = 12
CHAMFER_DIST = 1
BOSS_DIAMETER = 20
BOSS_HEIGHT = 4

plate = s3d.extrude("Part", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
rib_x = -PLATE_LENGTH / 2 + EDGE_CLEARANCE + RIB_WIDTH / 2
rib = s3d.at(s3d.extrude("rib", s3d.poly([(rib_x, 0), (rib_x + RIB_WIDTH, 0), (rib_x, RIB_THICKNESS)]), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=rib_x, z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(plate, boss)
# Source workplane points begin at x=12 and are added to the boss origin at rib_x.
hole_frames = s3d.grid(4, 1, HOLE_SPACING).move(x=11.5, y=PLATE_WIDTH / 2 - EDGE_CLEARANCE) + s3d.grid(4, 1, HOLE_SPACING).move(x=11.5, y=-PLATE_WIDTH / 2 + EDGE_CLEARANCE)
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(plate, CHAMFER_DIST, angle=30)