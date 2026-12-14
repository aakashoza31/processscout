import sand3d as s3d
HUB_RADIUS = 20.0
HUB_HEIGHT = 5.0
BLADE_SPAN = 60.0
BLADE_ROOT_CHORD = 10.0
BLADE_TIP_CHORD = 30.0
BLADE_THICKNESS = 4.0
PASSAGE_RADIUS = 2.0
PASSAGE_OFFSET = 3.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 4.0
NUM_BLADES = 4
hub = s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_HEIGHT)
s3d.hole(hub, HOLE_DIAMETER, on=s3d.ring(6, HUB_RADIUS * 0.7))
profile = [(HUB_RADIUS, 0), (HUB_RADIUS + BLADE_ROOT_CHORD / 2, 0), (HUB_RADIUS + BLADE_TIP_CHORD / 2, BLADE_SPAN), (HUB_RADIUS - BLADE_TIP_CHORD / 2, BLADE_SPAN), (HUB_RADIUS - BLADE_ROOT_CHORD / 2, 0)]
blade = s3d.extrude("Blade", s3d.poly(profile, chamfer=CHAMFER_SIZE), BLADE_THICKNESS)
passage_depth = BLADE_SPAN - 2 * PASSAGE_OFFSET + CHAMFER_SIZE * 2
passage = s3d.cylinder("Passage", PASSAGE_RADIUS * 2, passage_depth)
passage = s3d.at(passage, x=HUB_RADIUS + PASSAGE_OFFSET, y=BLADE_SPAN / 2, z=BLADE_THICKNESS / 2, ry=90)
s3d.cut(blade, passage)
blades = s3d.at(blade, on=s3d.ring(NUM_BLADES, 0))
s3d.join(hub, blades)
