import sand3d as s3d

BRACKET_LENGTH = 80.0
LEG_WIDTH = 20.0
THICKNESS = 5.0
LATTICE_SPACING = 10.0
LATTICE_THICKNESS = 2.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
FILLET_RADIUS = 2.0

x_leg = s3d.extrude("x leg", s3d.rect(BRACKET_LENGTH, LEG_WIDTH), THICKNESS)
y_leg = s3d.extrude("y leg", s3d.rect(LEG_WIDTH, BRACKET_LENGTH), THICKNESS)
base = s3d.join(x_leg, y_leg)
s3d.fillet(base, FILLET_RADIUS, edges="side")
cutter = s3d.extrude("lattice cut", s3d.rect(LATTICE_SPACING - LATTICE_THICKNESS, LATTICE_THICKNESS), THICKNESS + 0.01)
horizontal = s3d.grid(2, 8, LATTICE_SPACING, LATTICE_SPACING).move(x=LEG_WIDTH / 2, y=BRACKET_LENGTH / 2)
vertical = s3d.grid(8, 2, LATTICE_SPACING, LATTICE_SPACING).move(x=BRACKET_LENGTH / 2, y=LEG_WIDTH / 2).turn(rz=90)
vertical_cutter = s3d.copy(cutter)
h_tools = s3d.at(cutter, on=horizontal)
v_tools = s3d.at(vertical_cutter, on=vertical)
s3d.cut(base, h_tools, v_tools)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=THICKNESS)
s3d.join(base, boss)