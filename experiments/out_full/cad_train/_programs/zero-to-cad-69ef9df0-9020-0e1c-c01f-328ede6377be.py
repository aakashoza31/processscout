import sand3d as s3d
OVERALL_DIAMETER = 60.0
SKIRT_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_COUNT = 6
CHAMFER_SIZE = 0.8
BOSS_DIAMETER = 20.0
BOSS_DEPTH = 10.0
INNER_DIAMETER = OVERALL_DIAMETER - 2 * WALL_THICKNESS

rib_spacing = SKIRT_HEIGHT / (RIB_COUNT + 1)
outer_radius = OVERALL_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
profile = [(outer_radius, 0.0)]
for i in range(RIB_COUNT):
    z_pos = rib_spacing * (i + 1)
    profile.extend([
        (outer_radius, z_pos),
        (outer_radius + RIB_THICKNESS, z_pos),
        (outer_radius + RIB_THICKNESS, z_pos + RIB_HEIGHT),
        (outer_radius, z_pos + RIB_HEIGHT),
    ])
profile.extend([
    (outer_radius, SKIRT_HEIGHT - CHAMFER_SIZE),
    (outer_radius - CHAMFER_SIZE, SKIRT_HEIGHT),
    (inner_radius + CHAMFER_SIZE, SKIRT_HEIGHT),
    (inner_radius, SKIRT_HEIGHT - CHAMFER_SIZE),
    (inner_radius, 0.0),
])
sleeve = s3d.revolve("Sleeve", profile)