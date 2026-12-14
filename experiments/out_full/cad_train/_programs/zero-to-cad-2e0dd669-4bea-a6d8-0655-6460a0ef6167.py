import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
PLATE_THICKNESS = 8.0
FILLET_RADIUS = 2.0
BOSS_OFFSET_RADIUS = 25.0
POCKET_RADIUS = 12.0
BOSS_RADIUS = 8.0
POCKET_DEPTH = 3.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
profile = [(inner_radius + FILLET_RADIUS, 0), (outer_radius - FILLET_RADIUS, 0), s3d.arc(center=(outer_radius - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0), (outer_radius, PLATE_THICKNESS - FILLET_RADIUS), s3d.arc(center=(outer_radius - FILLET_RADIUS, PLATE_THICKNESS - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90), (inner_radius + FILLET_RADIUS, PLATE_THICKNESS), s3d.arc(center=(inner_radius + FILLET_RADIUS, PLATE_THICKNESS - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180), (inner_radius, FILLET_RADIUS), s3d.arc(center=(inner_radius + FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=180, end=270)]
plate = s3d.revolve("Annular plate", profile)
s3d.pocket(plate, s3d.circle(POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=s3d.Frame((BOSS_OFFSET_RADIUS, 0, PLATE_THICKNESS)))
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, PLATE_THICKNESS - POCKET_DEPTH + POCKET_DEPTH), x=BOSS_OFFSET_RADIUS, z=PLATE_THICKNESS - POCKET_DEPTH)
s3d.join(plate, boss)