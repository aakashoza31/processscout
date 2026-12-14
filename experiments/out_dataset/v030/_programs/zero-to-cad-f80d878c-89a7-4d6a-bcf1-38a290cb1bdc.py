import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 4.0
LENGTH = 60.0
BLIND_HOLE_DIAMETER = 20.0
BLIND_HOLE_DEPTH = 12.0
THREAD_INSERT_DIAMETER = 15.0
THREAD_INSERT_LENGTH = 20.0
THREAD_CLEARANCE = 0.5
RIB_THICKNESS = 3.0
RIB_RADIAL_DEPTH = WALL_THICKNESS - 0.8
RIB_LENGTH_MARGIN = 5.0
NUM_RIBS = 6
CHAMFER_SIZE = 0.8

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
rib_length = LENGTH - 2 * RIB_LENGTH_MARGIN
cutter_extra = WALL_THICKNESS
hole_diameter = THREAD_INSERT_DIAMETER - 2 * THREAD_CLEARANCE
rib_center_radius = inner_radius - RIB_RADIAL_DEPTH / 2
z_shift = rib_length / 2

body = s3d.at(s3d.cylinder("Part", OUTER_DIAMETER, LENGTH), z=z_shift)
cavity = s3d.at(s3d.cylinder("Cavity", inner_radius * 2, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS + z_shift)
body = s3d.cut(body, cavity)
pocket = s3d.at(s3d.cylinder("Blind pocket", BLIND_HOLE_DIAMETER, BLIND_HOLE_DEPTH + cutter_extra), z=(BLIND_HOLE_DEPTH - cutter_extra) / 2 - (BLIND_HOLE_DEPTH + cutter_extra) / 2 + z_shift)
body = s3d.cut(body, pocket)
boss = s3d.at(s3d.cylinder("Insert boss", THREAD_INSERT_DIAMETER, THREAD_INSERT_LENGTH), z=-THREAD_INSERT_LENGTH + z_shift)
body = s3d.join(body, boss)
hole_tool = s3d.at(s3d.cylinder("Screw clearance", hole_diameter, LENGTH + THREAD_INSERT_LENGTH + 2 * cutter_extra), z=(LENGTH - THREAD_INSERT_LENGTH) / 2 - (LENGTH + THREAD_INSERT_LENGTH + 2 * cutter_extra) / 2 + z_shift)
body = s3d.cut(body, hole_tool)
ribs = s3d.at(s3d.box("Internal rib", RIB_RADIAL_DEPTH, RIB_THICKNESS, rib_length), on=s3d.ring(NUM_RIBS, rib_center_radius).turn(rz=90))
body = s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
