import sand3d as s3d

OUTER_DIAMETER = 80.0
LENGTH = 60.0
WALL_THICKNESS = 5.0
RELIEF_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_Y = 20.0
HOLE_OFFSET_Z = 10.0
RIB_RADIAL_THICKNESS = 4.0
RIB_WIDTH = 15.0
RIB_AXIAL_LENGTH = 30.0

body = s3d.cylinder("Coupler", OUTER_DIAMETER, LENGTH)
cavity = s3d.cylinder("Shell cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
rib = s3d.box("Internal rib", RIB_RADIAL_THICKNESS, RIB_WIDTH, RIB_AXIAL_LENGTH)
rib = s3d.at(rib, x=OUTER_DIAMETER / 2 - WALL_THICKNESS + RIB_RADIAL_THICKNESS / 2, z=(LENGTH - RIB_AXIAL_LENGTH) / 2)
s3d.join(body, rib)
s3d.fillet(body, RELIEF_RADIUS, edges="all")
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_OFFSET_Y))