import sand3d as s3d
OUTER_DIAMETER = 80.0
LENGTH = 60.0
WALL_THICKNESS = 5.0
INLET_CHAMFER = 2.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_SPACING_ANGLE = 60.0
NUM_RIBS = int(360 / RIB_SPACING_ANGLE)
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
rib_length = LENGTH - 2 * WALL_THICKNESS
shell = s3d.tube("Outer shell", OUTER_DIAMETER, 2 * inner_radius, LENGTH)
rib = s3d.box("Rib", RIB_HEIGHT, RIB_THICKNESS, rib_length)
ribs = s3d.at(rib, x=RIB_HEIGHT / 2, z=WALL_THICKNESS, on=s3d.ring(NUM_RIBS, inner_radius + RIB_THICKNESS / 2))
s3d.join(shell, ribs)
s3d.chamfer(shell, INLET_CHAMFER, edges="bottom", angle=30)