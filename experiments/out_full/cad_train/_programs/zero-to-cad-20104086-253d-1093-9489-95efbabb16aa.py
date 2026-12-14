import sand3d as s3d

PLATE_SIZE = 80
BASE_THICKNESS = 6
RIM_WIDTH = 12
RIM_HEIGHT = 8
RIM_CHAMFER = 2
HOLE_DIAMETER = 5
HOLE_OFFSET = 15
RIB_THICKNESS = 3
RIB_HEIGHT = 3
RIB_SPACING = 20
CENTRAL_BOSS_DIAMETER = 20
CENTRAL_BOSS_HEIGHT = 4

outer_size = PLATE_SIZE + 2 * RIM_WIDTH
outer_top_size = outer_size - 2 * RIM_CHAMFER
plate = s3d.at(s3d.box("plate", PLATE_SIZE, PLATE_SIZE, BASE_THICKNESS), z=RIB_HEIGHT)
rim = s3d.at(s3d.extrude("rim", s3d.rect(outer_size, outer_size), RIM_HEIGHT, taper=14.036), z=RIB_HEIGHT + BASE_THICKNESS)
s3d.join(plate, rim)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), z=0)
ribs = s3d.at(rib, on=s3d.grid(4, 4, RIB_SPACING, RIB_SPACING))
s3d.join(plate, ribs)
boss = s3d.at(s3d.cylinder("boss", CENTRAL_BOSS_DIAMETER, CENTRAL_BOSS_HEIGHT), z=RIB_HEIGHT + BASE_THICKNESS + RIM_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))