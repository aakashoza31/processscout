import sand3d as s3d

OUTER_BACK_WIDTH = 80.0
OUTER_BACK_HEIGHT = 70.0
OUTER_FRONT_WIDTH = 60.0
OUTER_FRONT_HEIGHT = 50.0
DEPTH = 30.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 5.0
RIB_DEPTH = 5.0
RIB_CENTER_X = 0.0
RIB_CENTER_Z = -20.0
ENTRY_CHAMFER = 1.5
WIRE_HOLE_DIAMETER = 4.0
ENTRY_WIDTH = 12.0
ENTRY_HEIGHT = 8.0

back = s3d.Frame((0, 0, OUTER_BACK_HEIGHT/2), normal=(0, -1, 0), up=(0, 0, 1))
front = s3d.Frame((0, -DEPTH, OUTER_BACK_HEIGHT/2), normal=(0, -1, 0), up=(0, 0, 1))
outer = s3d.loft("SensorHousing", s3d.at(s3d.rect(OUTER_BACK_WIDTH, OUTER_BACK_HEIGHT), on=back), s3d.at(s3d.rect(OUTER_FRONT_WIDTH, OUTER_FRONT_HEIGHT), on=front))
inner_back_width = OUTER_BACK_WIDTH - 2 * WALL_THICKNESS
inner_back_height = OUTER_BACK_HEIGHT - 2 * WALL_THICKNESS
inner_front_width = OUTER_FRONT_WIDTH - 2 * WALL_THICKNESS
inner_front_height = OUTER_FRONT_HEIGHT - 2 * WALL_THICKNESS
inner_back = s3d.Frame((0, -WALL_THICKNESS, OUTER_BACK_HEIGHT/2), normal=(0, -1, 0), up=(0, 0, 1))
inner_front = s3d.Frame((0, -DEPTH+WALL_THICKNESS, OUTER_BACK_HEIGHT/2), normal=(0, -1, 0), up=(0, 0, 1))
cavity = s3d.loft("Cavity", s3d.at(s3d.rect(inner_back_width, inner_back_height), on=inner_back), s3d.at(s3d.rect(inner_front_width, inner_front_height), on=inner_front))
s3d.cut(outer, cavity)
rib = s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
rib = s3d.at(rib, x=RIB_CENTER_X, y=-DEPTH-RIB_DEPTH/2, z=OUTER_BACK_HEIGHT/2+RIB_CENTER_Z-RIB_HEIGHT/2)
s3d.join(outer, rib)
s3d.hole(outer, WIRE_HOLE_DIAMETER, on=s3d.Frame((0, -DEPTH/2, OUTER_BACK_HEIGHT/2), normal=(0, 1, 0), up=(0, 0, 1)), depth=DEPTH+2*WALL_THICKNESS+2*RIB_DEPTH)