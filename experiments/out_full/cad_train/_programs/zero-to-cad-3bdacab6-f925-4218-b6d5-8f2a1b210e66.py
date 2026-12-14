import sand3d as s3d

PULLEY_OUTER_DIAMETER = 80.0
PULLEY_WIDTH = 15.0
WALL_THICKNESS = 4.0
BORE_DIAMETER = 20.0
RIB_COUNT = 6
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
RIB_CHAMFER = 0.5

pulley = s3d.cylinder("Pulley", PULLEY_OUTER_DIAMETER, PULLEY_WIDTH)
cavity = s3d.at(s3d.cylinder("Cavity", PULLEY_OUTER_DIAMETER - 2 * WALL_THICKNESS, PULLEY_WIDTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(pulley, cavity)
s3d.hole(pulley, BORE_DIAMETER)
rib = s3d.box("Rib", RIB_HEIGHT, RIB_WIDTH, PULLEY_WIDTH)
s3d.chamfer(rib, RIB_CHAMFER)
rib_frames = s3d.ring(RIB_COUNT, PULLEY_OUTER_DIAMETER / 2 + RIB_HEIGHT / 4)
ribs = s3d.at(rib, on=rib_frames)
s3d.join(pulley, ribs)