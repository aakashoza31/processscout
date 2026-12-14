import sand3d as s3d

OVERALL_SPAN = 80.0
ARM_WIDTH = 20.0
THICKNESS = 15.0
CAVITY_DIAMETER = 20.0
HOLE_CLEARANCE_DIA = 6.5
HOLE_OFFSET = ARM_WIDTH / 2 + 5.0
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 3.0
RIB_SPACING = 10.0
BOSS_DIA = 15.0
BOSS_HEIGHT = 5.0

base = s3d.extrude("CrossBase", s3d.poly([(-ARM_WIDTH / 2, -OVERALL_SPAN / 2), (ARM_WIDTH / 2, -OVERALL_SPAN / 2), (ARM_WIDTH / 2, -ARM_WIDTH / 2), (OVERALL_SPAN / 2, -ARM_WIDTH / 2), (OVERALL_SPAN / 2, ARM_WIDTH / 2), (ARM_WIDTH / 2, ARM_WIDTH / 2), (ARM_WIDTH / 2, OVERALL_SPAN / 2), (-ARM_WIDTH / 2, OVERALL_SPAN / 2), (-ARM_WIDTH / 2, ARM_WIDTH / 2), (-OVERALL_SPAN / 2, ARM_WIDTH / 2), (-OVERALL_SPAN / 2, -ARM_WIDTH / 2), (-ARM_WIDTH / 2, -ARM_WIDTH / 2)]), THICKNESS)
s3d.hole(base, CAVITY_DIAMETER)
s3d.hole(base, HOLE_CLEARANCE_DIA, on=s3d.ring(4, HOLE_OFFSET))
rib_count = int((OVERALL_SPAN - ARM_WIDTH) / RIB_SPACING) + 1
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, OVERALL_SPAN, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=-RIB_SPACING / 2), z=0)
s3d.join(base, ribs)
boss = s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT)
s3d.join(base, boss)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")