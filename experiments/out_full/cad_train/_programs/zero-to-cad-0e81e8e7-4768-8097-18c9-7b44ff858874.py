import sand3d as s3d

KNOB_OUTER_DIA = 60.0
KNOB_HEIGHT = 20.0
WALL_THICKNESS = 4.0
VENT_HOLE_DIA = 4.0
VENT_HOLE_COUNT = 12
CHAMFER_SIZE = 1.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 8.0
TAB_THICKNESS = 4.0

outer_radius = KNOB_OUTER_DIA / 2
inner_radius = outer_radius - WALL_THICKNESS
vent_radius = outer_radius - WALL_THICKNESS / 2

body = s3d.tube("Knob", KNOB_OUTER_DIA, 2 * inner_radius, KNOB_HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
tab = s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS)
tab = s3d.at(tab, x=outer_radius, z=0)
s3d.chamfer(tab, CHAMFER_SIZE / 2, angle=30)
s3d.join(body, tab)
vent = s3d.cylinder("Vent cutter", VENT_HOLE_DIA, 2 * WALL_THICKNESS)
vent = s3d.at(vent, z=-WALL_THICKNESS, ry=90)
s3d.cut(body, s3d.at(vent, on=s3d.ring(VENT_HOLE_COUNT, vent_radius).move(z=KNOB_HEIGHT / 2)))