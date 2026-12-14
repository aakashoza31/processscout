import sand3d as s3d

ARM_LENGTH = 80
ARM_WIDTH = 20
ARM_THICKNESS = 10
BOSS_OUTER_DIAMETER = 30
BOSS_LENGTH = 40
WALL_THICKNESS = 3
CAVITY_DIAMETER = 8
BOLT_HOLE_DIAMETER = 6
COUNTERBORE_DIAMETER = 10
COUNTERBORE_DEPTH = 3
RIB_WIDTH = 5
RIB_LENGTH = ARM_WIDTH - 2
RIB_HEIGHT = 2
SLOT_WIDTH = 4
SLOT_LENGTH = 30
EDGE_CHAMFER = 1

boss_radius = BOSS_OUTER_DIAMETER / 2
cavity_width = ARM_WIDTH - 2 * WALL_THICKNESS
cavity_length = ARM_LENGTH - 2 * WALL_THICKNESS
cavity_height = ARM_THICKNESS - 2 * WALL_THICKNESS
boss_inner_radius = boss_radius - WALL_THICKNESS
boss_cavity_height = BOSS_LENGTH - 2 * WALL_THICKNESS
cutter_extra = WALL_THICKNESS * 2
cutter_length = ARM_LENGTH + BOSS_LENGTH + cutter_extra

arm = s3d.extrude("arm", s3d.rect(ARM_WIDTH, ARM_LENGTH), ARM_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_OUTER_DIAMETER, BOSS_LENGTH), x=0, y=ARM_WIDTH / 2 + boss_radius, z=ARM_THICKNESS)
part = s3d.join(arm, boss)
# Enclosed hollow regions inside the arm and boss.
arm_cavity = s3d.at(s3d.box("arm cavity", cavity_width, cavity_length, cavity_height), z=WALL_THICKNESS)
s3d.cut(part, arm_cavity)
boss_cavity = s3d.at(s3d.cylinder("boss cavity", 2 * boss_inner_radius, boss_cavity_height), x=0, y=ARM_WIDTH / 2 + boss_radius, z=ARM_THICKNESS + WALL_THICKNESS)
s3d.cut(part, boss_cavity)
# Longitudinal bore runs along Y through the arm and boss foot.
s3d.hole(part, CAVITY_DIAMETER, on=s3d.local(part, 0, 0, 0, rx=90))
# Boss axial bolt hole and counterbore.
s3d.hole(part, BOLT_HOLE_DIAMETER, on=(0, ARM_LENGTH / 2 - 10), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
rib = s3d.at(s3d.box("top rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=0, y=ARM_WIDTH / 2 + boss_radius, z=ARM_THICKNESS + BOSS_LENGTH)
s3d.join(part, rib)
slot = s3d.at(s3d.box("side slot", ARM_THICKNESS + cutter_extra, SLOT_WIDTH, SLOT_LENGTH), x=ARM_WIDTH / 2 - (ARM_THICKNESS + cutter_extra) / 2, z=-SLOT_LENGTH/2 + ARM_THICKNESS/2)
s3d.cut(part, slot)
s3d.chamfer(part, EDGE_CHAMFER, angle=30)
s3d.transform(part, y=-ARM_WIDTH/2 - boss_radius/2)
s3d.transform(part, z=0)