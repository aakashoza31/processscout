import sand3d as s3d

MAIN_LENGTH = 100.0
MAIN_DIAMETER = 30.0
BRANCH_LENGTH = 60.0
BRANCH_DIAMETER = 20.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 10.0
RIB_COUNT = 4
RIB_OFFSET_FROM_END = 10.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0

main_radius = MAIN_DIAMETER / 2
inner_main_radius = main_radius - WALL_THICKNESS
outer = s3d.cylinder("outer", MAIN_DIAMETER, MAIN_LENGTH)
outer = s3d.at(outer, x=-1.25)
inner = s3d.at(s3d.cylinder("inner", 2 * inner_main_radius, MAIN_LENGTH - 2 * WALL_THICKNESS), x=-1.25, z=WALL_THICKNESS)
s3d.cut(outer, inner)
s3d.hole(outer, HOLE_DIAMETER)
rib_x = BRANCH_LENGTH / 2 - RIB_OFFSET_FROM_END - WALL_THICKNESS - WALL_THICKNESS - 1.25
rib_tool = s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
ribs = [s3d.at(s3d.copy(rib_tool), x=rib_x, y=BRANCH_DIAMETER / 2 - 1.0, z=MAIN_LENGTH / 2), s3d.at(s3d.copy(rib_tool), x=rib_x, y=0, z=MAIN_LENGTH / 2 + BRANCH_DIAMETER / 2 - 1.0), s3d.at(s3d.copy(rib_tool), x=rib_x, y=-(BRANCH_DIAMETER / 2 - 1.0), z=MAIN_LENGTH / 2), s3d.at(s3d.copy(rib_tool), x=rib_x, y=0, z=MAIN_LENGTH / 2 - (BRANCH_DIAMETER / 2 - 1.0))]
s3d.delete(rib_tool)
s3d.join(outer, ribs)
