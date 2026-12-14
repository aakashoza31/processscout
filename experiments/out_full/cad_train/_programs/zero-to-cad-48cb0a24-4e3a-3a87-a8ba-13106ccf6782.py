import sand3d as s3d

ARM_LENGTH = 70.0
LEG_HEIGHT = 80.0
LEG_WIDTH = 20.0
THICKNESS = 12.0
RIB_THICK = 5.0
RIB_MARGIN = 5.0
M8_CLEARANCE = 9.0
HOLE_START_OFFSET = 10.0
HOLE_SPACING = 20.0
HOLE_COUNT = 4
CHAMFER = 0.5

base = s3d.extrude("L_base", s3d.poly([(-ARM_LENGTH / 2 + 2.5, -LEG_HEIGHT / 2), (ARM_LENGTH / 2 + 2.5, -LEG_HEIGHT / 2), (ARM_LENGTH / 2 + 2.5, -LEG_HEIGHT / 2 + LEG_WIDTH), (-ARM_LENGTH / 2 + LEG_WIDTH + 2.5, -LEG_HEIGHT / 2 + LEG_WIDTH), (-ARM_LENGTH / 2 + LEG_WIDTH + 2.5, LEG_HEIGHT / 2), (-ARM_LENGTH / 2 + 2.5, LEG_HEIGHT / 2)]), THICKNESS)
base = s3d.at(base, z=LEG_HEIGHT / 2 - RIB_MARGIN - THICKNESS / 2)
s3d.chamfer(base, CHAMFER, edges="side")
rib = s3d.box("rib", RIB_THICK, RIB_THICK, LEG_HEIGHT - 2 * RIB_MARGIN)
rib = s3d.at(rib, x=-ARM_LENGTH / 2, y=0, z=0)
s3d.join(base, rib)
holes = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=LEG_WIDTH + HOLE_START_OFFSET + (HOLE_COUNT - 1) * HOLE_SPACING / 2 - ARM_LENGTH / 2 + 2.5, y=LEG_WIDTH / 2 - LEG_HEIGHT / 2)
s3d.hole(base, M8_CLEARANCE, on=holes)
